// Drives the Falco desktop app (macOS) through the accessibility tree.
// Needs Accessibility permission for the terminal; no screen recording needed.
//   swiftc -O falco.swift -o /tmp/falco
//   falco list            every row of "Documents ajoutés" (scrolls the virtual list)
//   falco check FILE      stage one file, verify it, cancel (nothing is uploaded)
//   falco import FILE...  upload files, verify the staged names, confirm, report
//   falco download DIR NAME  save one listed document (its file name in the list) into DIR
import Cocoa

func attr(_ e: AXUIElement, _ k: String) -> AnyObject? {
    var v: AnyObject?
    AXUIElementCopyAttributeValue(e, k as CFString, &v)
    return v
}
func str(_ e: AXUIElement, _ k: String) -> String { attr(e, k) as? String ?? "" }
func kids(_ e: AXUIElement) -> [AXUIElement] { attr(e, "AXChildren") as? [AXUIElement] ?? [] }
func fail(_ m: String) -> Never { print("FAIL: \(m)"); exit(1) }

guard let app = NSWorkspace.shared.runningApplications.first(where: { $0.bundleIdentifier == "be.horus-software.mobile" })
else { fail("Falco is not running") }
let root = AXUIElementCreateApplication(app.processIdentifier)
AXUIElementSetAttributeValue(root, "AXManualAccessibility" as CFString, kCFBooleanTrue)

func walk(_ e: AXUIElement, _ f: (AXUIElement) -> Void) { f(e); kids(e).forEach { walk($0, f) } }
func all(_ test: (AXUIElement) -> Bool) -> [AXUIElement] {
    var out: [AXUIElement] = []
    walk(root) { if test($0) { out.append($0) } }
    return out
}
func texts() -> [String] { all { str($0, "AXRole") == "AXStaticText" }.map { str($0, "AXValue") } }
func find(_ role: String, _ key: String, _ value: String) -> AXUIElement? {
    all { str($0, "AXRole") == role && str($0, key).contains(value) }.first
}
func waitFor<T>(_ secs: Double, _ f: () -> T?) -> T? {
    let end = Date().addingTimeInterval(secs)
    while Date() < end { if let r = f() { return r }; usleep(400_000) }
    return nil
}
func press(_ e: AXUIElement) { AXUIElementPerformAction(e, "AXPress" as CFString) }
// Sends two keys (cmd+shift+G, Return), so nobody may type or switch app while this runs:
// a focus change sends the key to the other app. Hence the frontmost and value checks.
func selectInDialog(_ path: String) {
    let script = """
        on run argv
          tell application "System Events" to tell process "Falco"
            set frontmost to true
            delay 0.6
            if not frontmost then error "Falco lost focus"
            if not (exists sheet 1 of sheet 1 of window 1) then keystroke "g" using {command down, shift down}
            repeat 20 times
              if exists sheet 1 of sheet 1 of window 1 then exit repeat
              delay 0.3
            end repeat
            set f to text field 1 of sheet 1 of sheet 1 of window 1
            set value of f to (item 1 of argv)
            delay 0.8
            if (value of f) is not (item 1 of argv) then error "path field changed, keep hands off the keyboard"
            if not frontmost then error "Falco lost focus"
            key code 36
            delay 1
          end tell
        end run
        """
    let p = Process()
    p.executableURL = URL(fileURLWithPath: "/usr/bin/osascript")
    p.arguments = ["-e", script, path]
    guard (try? p.run()) != nil else { fail("osascript did not start") }
    p.waitUntilExit()
    if p.terminationStatus != 0 { fail("could not select the file in the dialog") }
}
// Status icons only carry their text ("Une erreur est survenue...") in AXCustomContent.
func hasUploadError() -> Bool {
    all { e in
        guard let d = attr(e, "AXCustomContent") as? Data,
              let p = try? PropertyListSerialization.propertyList(from: d, format: nil) as? [String: Any],
              let o = p["$objects"] as? [Any] else { return false }
        return o.contains { ($0 as? String)?.contains("erreur est survenue") ?? false }
    }.isEmpty == false
}

func list() {
    var seen = Set<String>()
    for up in [false, true] {
        var idle = 0
        let end = Date().addingTimeInterval(45)
        while idle < 5 && Date() < end {
            var rows: [[String]] = [], menus: [AXUIElement] = []
            walk(root) { e in
                switch str(e, "AXRole") {
                case "AXCheckBox": rows.append([])
                case "AXStaticText" where !rows.isEmpty: rows[rows.count - 1].append(str(e, "AXValue"))
                case "AXPopUpButton": menus.append(e)
                default: break
                }
            }
            let new = rows.map { $0.joined(separator: " | ") }.filter { seen.insert($0).inserted }
            new.forEach { print($0) }
            idle = new.isEmpty ? idle + 1 : 0
            if let m = up ? menus.first : menus.last { AXUIElementPerformAction(m, "AXScrollToVisible" as CFString) }
            usleep(400_000)
        }
    }
}

func upload(_ path: String, dryRun: Bool = false) {
    let name = (path as NSString).lastPathComponent
    guard path.hasPrefix("/"), FileManager.default.fileExists(atPath: path) else { fail("need an existing absolute path: \(path)") }
    guard let zone = waitFor(10, { find("AXStaticText", "AXValue", "importer des fichiers") })
    else { fail("open the 'Documents ajoutés' page in Falco first") }
    app.activate(options: [])
    usleep(500_000)
    if find("AXButton", "AXIdentifier", "OKButton") == nil { press(zone) }
    guard waitFor(8, { find("AXButton", "AXIdentifier", "OKButton") }) != nil else { fail("file dialog did not open") }
    let sheets = { all { str($0, "AXRole") == "AXSheet" } }
    selectInDialog(path)
    guard let ok = waitFor(8, { () -> AXUIElement? in
        guard sheets().count == 1, let b = find("AXButton", "AXIdentifier", "OKButton"),
              attr(b, "AXEnabled") as? Bool == true else { return nil }
        return b
    }) else { fail("file was not selected") }
    press(ok)
    // Confirm only when Falco staged exactly this file.
    guard let confirm = waitFor(12, { find("AXButton", "AXTitle", "Confirmer l'import") }) else { fail("import screen did not open") }
    let staged = texts().filter { $0.lowercased().hasSuffix(".pdf") }
    guard staged == [name] else { fail("staged \(staged), expected \(name): cancel it in Falco") }
    if dryRun {
        guard let cancel = find("AXButton", "AXTitle", "Annuler l'import") else { fail("no cancel button") }
        press(cancel)
        print("DRY RUN OK \(name): staged, verified, cancelled")
        return
    }
    // Falco ignores the press when it is not frontmost: activate, and press again while still staged.
    var presses = 0, last = Date.distantPast
    let done = waitFor(40) { () -> String? in
        if hasUploadError() { return "error" }
        if presses < 3, Date().timeIntervalSince(last) > 6,
           let b = presses == 0 ? confirm : find("AXButton", "AXTitle", "Confirmer l'import"),
           attr(b, "AXEnabled") as? Bool ?? true {
            app.activate(options: [])
            usleep(600_000)
            press(b)
            presses += 1
            last = Date()
        }
        return find("AXButton", "AXTitle", "Confirmer l'import") == nil && texts().contains(name) ? "ok" : nil
    }
    switch done {
    case "ok": print("OK \(name)")
    case "error": fail("Falco refused \(name): cancel the import, restart Falco, retry")
    default: fail("no result for \(name): check the list before retrying")
    }
}

// Download: "Salvar" / "Save" / "Enregistrer" is the button of the macOS save dialog, not Falco's own form.
let SAVE = ["Salvar","Save","Enregistrer"]
func panelBox() -> AXUIElement? {
    all { ["AXSheet","AXWindow","AXDialog"].contains(str($0,"AXRole")) && kids($0).contains { str($0,"AXRole") == "AXButton" && SAVE.contains(str($0,"AXTitle")) } && kids($0).contains { str($0,"AXRole") == "AXPopUpButton" } && kids($0).contains { str($0,"AXRole") == "AXTextField" } }.first
}
func place(_ s: AXUIElement) -> String { kids(s).first { str($0,"AXRole") == "AXPopUpButton" }.map { str($0,"AXValue") } ?? "" }
func gotoFolder(_ dir: String) {
    let script = """
    on run argv
      tell application "System Events" to tell process "Falco"
        set frontmost to true
        delay 0.5
        if not frontmost then error "Falco lost focus"
        keystroke "g" using {command down, shift down}
        set f to missing value
        repeat 20 times
          delay 0.3
          if exists sheet 1 of sheet 1 of window 1 then
            set f to text field 1 of sheet 1 of sheet 1 of window 1
          else if exists sheet 1 of window 1 then
            if not (exists button "Salvar" of sheet 1 of window 1) then set f to text field 1 of sheet 1 of window 1
          end if
          if f is not missing value then exit repeat
        end repeat
        if f is missing value then error "no go-to field"
        set value of f to (item 1 of argv)
        delay 0.7
        if (value of f) is not (item 1 of argv) then error "path changed"
        if not frontmost then error "Falco lost focus"
        key code 36
        delay 0.8
      end tell
    end run
    """
    let p = Process(); p.executableURL = URL(fileURLWithPath: "/usr/bin/osascript"); p.arguments = ["-e", script, dir]
    guard (try? p.run()) != nil else { fail("osascript") }
    p.waitUntilExit(); if p.terminationStatus != 0 { fail("could not set the folder, keep hands off the keyboard") }
}
func save(_ dir: String, _ stem: String) -> String {
    guard let s = waitFor(20, { panelBox() }) else { fail("no save dialog") }
    let folder = (dir as NSString).lastPathComponent
    app.activate(options: []); usleep(600_000)
    if place(s) != folder { gotoFolder(dir) }
    guard let s2 = waitFor(6, { () -> AXUIElement? in guard let x = panelBox(), place(x) == folder else { return nil }; return x }) else { fail("folder not set") }
    let f = kids(s2).first { str($0,"AXRole") == "AXTextField" }!
    let orig = str(f,"AXValue"), ext = (orig as NSString).pathExtension
    let name = stem + "." + (ext.isEmpty ? "pdf" : ext)
    AXUIElementSetAttributeValue(f, "AXValue" as CFString, name as CFString); usleep(250_000)
    guard str(f,"AXValue") == name else { fail("name not set") }
    press(kids(s2).first { str($0,"AXRole") == "AXButton" && SAVE.contains(str($0,"AXTitle")) }!)
    if waitFor(3, { FileManager.default.fileExists(atPath: dir + "/" + name) ? true : nil }) == nil, let x = panelBox() {
        app.activate(options: []); usleep(500_000)
        press(kids(x).first { str($0,"AXRole") == "AXButton" && SAVE.contains(str($0,"AXTitle")) }!)
    }
    guard waitFor(8, { FileManager.default.fileExists(atPath: dir + "/" + name) ? true : nil }) != nil else { fail("file not written") }
    _ = waitFor(6, { panelBox() == nil ? true : nil })
    return name
}
func tip(_ e: AXUIElement) -> [String] {
    guard let d = attr(e, "AXCustomContent") as? Data, let p = try? PropertyListSerialization.propertyList(from: d, format: nil) as? [String: Any], let o = p["$objects"] as? [Any] else { return [] }
    return o.compactMap { $0 as? String }
}
func tipButton(_ t: String) -> AXUIElement? { all { str($0,"AXRole") == "AXButton" && tip($0).contains(t) }.first }
func rowMenu(_ name: String) -> AXUIElement? {
    for up in [false, true, false] {
        var last = "", idle = 0
        while idle < 5 {
            var inRow = false, hit: AXUIElement? = nil, menus: [AXUIElement] = [], sig = ""
            walk(root) { e in
                switch str(e, "AXRole") {
                case "AXCheckBox": inRow = false
                case "AXStaticText": let v = str(e, "AXValue"); sig += v; if v == name { inRow = true }
                case "AXPopUpButton": menus.append(e); if inRow && hit == nil { hit = e }
                default: break
                }
            }
            if let h = hit { return h }
            idle = sig == last ? idle + 1 : 0; last = sig
            if let m = up ? menus.first : menus.last { AXUIElementPerformAction(m, "AXScrollToVisible" as CFString) }
            usleep(300_000)
        }
    }
    return nil
}
func closeDialog() {
    if find("AXHeading", "AXTitle", "Fichiers à télécharger") != nil, let b = find("AXButton", "AXTitle", "Annuler") { press(b); usleep(900_000) }
}
func openDialog(_ name: String) -> [String] {
    closeDialog()
    if let c = tipButton("Fermer") { press(c); usleep(900_000) }
    guard let m = rowMenu(name) else { fail("row not found: \(name)") }
    AXUIElementPerformAction(m, "AXScrollToVisible" as CFString); usleep(300_000); press(m)
    guard let i = waitFor(5, { find("AXMenuItem", "AXTitle", "Ouvrir document") }) else { fail("no open item: \(name)") }
    press(i)
    guard waitFor(12, { all { str($0,"AXRole") == "AXHeading" && str($0,"AXTitle").contains(name) }.first }) != nil else { fail("panel is not \(name)") }
    guard let d = waitFor(8, { tipButton("Télécharger") }) else { fail("no download button") }
    usleep(800_000); press(d)
    guard waitFor(10, { find("AXHeading", "AXTitle", "Fichiers à télécharger") }) != nil else { fail("no file dialog") }
    usleep(500_000)
    var on = false, t: [String] = []
    walk(root) { e in
        if str(e,"AXRole") == "AXHeading" { on = str(e,"AXTitle").contains("Fichiers à télécharger") }
        if on, ["AXStaticText","AXCheckBox"].contains(str(e,"AXRole")) { t.append(str(e,"AXRole") + ":" + str(e,"AXValue") + ((attr(e,"AXValue") as? Int).map(String.init) ?? "")) }
    }
    return t
}
struct F { let box: AXUIElement; let name: String; let section: String }
func files() -> [F] {
    var out: [F] = [], sec = "", box: AXUIElement? = nil, on = false
    walk(root) { e in
        switch str(e,"AXRole") {
        case "AXHeading": let t = str(e,"AXTitle"); if t.contains("Fichiers à télécharger") { on = true; sec = "main" } else if on { sec = t }
        case "AXCheckBox" where on: box = e
        case "AXStaticText" where on: if let b = box { out.append(F(box: b, name: str(e,"AXValue"), section: sec)); box = nil }
        default: break
        }
    }
    return out
}
func checked(_ e: AXUIElement) -> Bool { (attr(e,"AXValue") as? Int ?? 0) == 1 }
func choose(_ want: [String]) {
    for f in files() where checked(f.box) != want.contains(f.name) { press(f.box); usleep(350_000) }
    let got = files().filter { checked($0.box) }.map { $0.name }
    guard Set(got) == Set(want) else { fail("selected \(got), wanted \(want)") }
}
func download() { guard let b = all({ str($0,"AXRole") == "AXButton" && str($0,"AXTitle") == "Télécharger" }).last else { fail("no confirm button") }; press(b) }
// Read-only: opens the document panel and saves its files (several files = one zip).
func download(_ dir: String, _ name: String) {
    guard dir.hasPrefix("/"), FileManager.default.fileExists(atPath: dir) else { fail("need an existing absolute folder: \(dir)") }
    _ = openDialog(name)
    if find("AXButton", "AXTitle", "Tout sélectionner") != nil { choose(files().map { $0.name }) }
    let n = files().count
    download()
    print("OK \(save(dir, (name as NSString).deletingPathExtension)) (\(n) files)")
    closeDialog()
    // An open panel shows its file name, which would break the staged-file check of the next import.
    if let b = tipButton("Fermer") { app.activate(options: []); usleep(500_000); press(b); usleep(900_000) }
}

let args = Array(CommandLine.arguments.dropFirst())
switch args.first {
case "list": list()
case "import" where args.count > 1: args.dropFirst().forEach { upload($0) }
case "check" where args.count == 2: upload(args[1], dryRun: true)
case "download" where args.count == 3: download(args[1], args[2])
default: print("usage: falco list | falco check FILE | falco import FILE... | falco download DIR NAME")
}
