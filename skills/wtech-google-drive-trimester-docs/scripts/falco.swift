// Drives the Falco desktop app (macOS) through the accessibility tree.
// Needs Accessibility permission for the terminal; no screen recording needed.
//   swiftc -O falco.swift -o /tmp/falco
//   falco list            every row of "Documents ajoutés" (scrolls the virtual list)
//   falco check FILE      stage one file, verify it, cancel (nothing is uploaded)
//   falco import FILE...  upload files, verify the staged names, confirm, report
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
    press(confirm)
    let done = waitFor(30) { () -> String? in
        if hasUploadError() { return "error" }
        return find("AXButton", "AXTitle", "Confirmer l'import") == nil && texts().contains(name) ? "ok" : nil
    }
    switch done {
    case "ok": print("OK \(name)")
    case "error": fail("Falco refused \(name): cancel the import, restart Falco, retry")
    default: fail("no result for \(name): check the list before retrying")
    }
}

let args = Array(CommandLine.arguments.dropFirst())
switch args.first {
case "list": list()
case "import" where args.count > 1: args.dropFirst().forEach { upload($0) }
case "check" where args.count == 2: upload(args[1], dryRun: true)
default: print("usage: falco list | falco check FILE | falco import FILE...")
}
