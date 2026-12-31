import SwiftUI
import WebKit
import AVFoundation

@main
struct CookingJourneyApp: App {
    init() {
        // Ambient: respects the mute switch and doesn't stop the player's own music.
        try? AVAudioSession.sharedInstance().setCategory(.ambient)
    }
    var body: some Scene {
        WindowGroup {
            GameView()
                .ignoresSafeArea()
                .background(Color("LaunchBG").ignoresSafeArea())
                .statusBarHidden()
                .persistentSystemOverlays(.hidden)
                .defersSystemGestures(on: .all)
        }
    }
}

/// Hosts the bundled game (www/) and gives it native saves and haptics.
struct GameView: UIViewRepresentable {
    func makeCoordinator() -> Bridge { Bridge() }

    func makeUIView(context: Context) -> WKWebView {
        let config = WKWebViewConfiguration()
        config.allowsInlineMediaPlayback = true
        config.mediaTypesRequiringUserActionForPlayback = []
        config.userContentController.add(context.coordinator, name: "cj")
        let web = WKWebView(frame: .zero, configuration: config)
        web.navigationDelegate = context.coordinator
        web.isOpaque = false
        web.backgroundColor = UIColor(named: "LaunchBG")
        web.scrollView.isScrollEnabled = false
        web.scrollView.contentInsetAdjustmentBehavior = .never
        #if DEBUG
        web.isInspectable = true
        #endif
        context.coordinator.load(web)
        return web
    }
    func updateUIView(_ web: WKWebView, context: Context) {}
}

@MainActor
final class Bridge: NSObject, WKScriptMessageHandler, WKNavigationDelegate {
    private let saveKey = "save"

    func load(_ web: WKWebView) {
        let version = Bundle.main.infoDictionary?["CFBundleShortVersionString"] as? String ?? ""
        var js = "window.__VER=\(literal(version));"
        if let save = UserDefaults.standard.string(forKey: saveKey) { js += "window.__SAVE=\(literal(save));" }
        if let demo = UserDefaults.standard.string(forKey: "demo") { js += "window.__DEMO=\(literal(demo));" }
        let scripts = web.configuration.userContentController
        scripts.removeAllUserScripts()
        scripts.addUserScript(WKUserScript(source: js, injectionTime: .atDocumentStart, forMainFrameOnly: true))
        guard let www = Bundle.main.url(forResource: "www", withExtension: nil) else { return }
        web.loadFileURL(www.appendingPathComponent("index.html"), allowingReadAccessTo: www)
    }

    private func literal(_ s: String) -> String {
        guard let data = try? JSONEncoder().encode(s) else { return "null" }
        return String(decoding: data, as: UTF8.self)
    }

    func userContentController(_ controller: WKUserContentController, didReceive message: WKScriptMessage) {
        guard let body = message.body as? [String: Any], let type = body["t"] as? String else { return }
        switch type {
        case "save":
            if let json = body["j"] as? String { UserDefaults.standard.set(json, forKey: saveKey) }
        case "log":
            print("CJLOG", body["s"] as? String ?? "")
        case "haptic":
            switch body["k"] as? String {
            case "light": UIImpactFeedbackGenerator(style: .light).impactOccurred()
            case "medium": UIImpactFeedbackGenerator(style: .medium).impactOccurred()
            case "success": UINotificationFeedbackGenerator().notificationOccurred(.success)
            case "warning": UINotificationFeedbackGenerator().notificationOccurred(.warning)
            case "error": UINotificationFeedbackGenerator().notificationOccurred(.error)
            default: break
            }
        default: break
        }
    }

    // iOS can kill the web process in the background; bring the game back from the last save.
    func webViewWebContentProcessDidTerminate(_ webView: WKWebView) { load(webView) }
}
