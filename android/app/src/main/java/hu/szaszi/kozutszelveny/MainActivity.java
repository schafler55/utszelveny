package hu.szaszi.kozutszelveny;

import android.Manifest;
import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.ActivityNotFoundException;
import android.content.ContentResolver;
import android.content.ContentValues;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.ActivityInfo;
import android.content.pm.PackageManager;
import android.location.GnssStatus;
import android.location.Location;
import android.location.LocationListener;
import android.location.LocationManager;
import android.media.MediaScannerConnection;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.os.Handler;
import android.os.Looper;
import android.os.ParcelFileDescriptor;
import android.provider.DocumentsContract;
import android.provider.MediaStore;
import android.util.Base64;
import android.graphics.Insets;
import android.view.KeyEvent;
import android.view.ViewGroup;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.view.WindowManager;
import android.webkit.GeolocationPermissions;
import android.webkit.JavascriptInterface;
import android.webkit.PermissionRequest;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;
import android.window.OnBackInvokedCallback;
import android.window.OnBackInvokedDispatcher;

import org.json.JSONObject;

import java.io.ByteArrayInputStream;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.OutputStream;
import java.net.URLConnection;
import java.nio.ByteBuffer;
import java.nio.channels.FileChannel;
import java.util.Collections;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;

/**
 * ÚtSzelvény – Android wrapper.
 * The whole app is assets/index.html (the same file as the web app); this class only shows it,
 * asks for the location (GNSS) and camera permissions, passes the satellite status to the page, keeps the screen on,
 * and through the "AndroidBridge" JS bridge saves files (photo → the folder chosen in the Fotó settings, by default
 * DCIM/ÚtSzelvény; CSV → Download), shares them and copies text to the clipboard. A video of the Fotó page arrives in
 * pieces while it is being recorded and goes into the same folder (vidOpen, vidWrite, vidClose).
 * Texts: this class shows no Hungarian text of its own. Failures go to the page as codes ("write", "scan:<path>"),
 * whose texts are in the "native" group of the page's texts block; the share sheet title comes from the page.
 * HUD mode: full screen, maximum brightness and a locked orientation (setHud).
 * Edge to edge (Android 11+; Android 15+ forces it for apps targeting API 35+): the page runs behind the status and
 * navigation bars; their sizes go to the page as the CSS variables --sat / --sab (sendInsets), the keyboard shrinks
 * the WebView. Back button: Android 13+ OnBackInvokedCallback (apps targeting API 36 no longer get onBackPressed).
 * The page is loaded from https://appassets.androidplatform.net (a secure context), so geolocation and the camera
 * work, and OpenStreetMap gets a Referer header. That address is served from the APK's assets folder by
 * assetResponse below; the app uses no library, only the Android platform.
 */
public class MainActivity extends Activity {

    private static final String HOST = "appassets.androidplatform.net";
    private static final String START_URL = "https://" + HOST + "/assets/index.html";
    private static final String FOLDER = "ÚtSzelvény";
    private static final int REQ_LOCATION = 1;
    private static final int REQ_CAMERA = 2;
    private static final int REQ_STORAGE = 3;
    private static final int REQ_TREE = 4;
    private static final int REQ_PRECISE = 5;
    private static final int REQ_FILE = 6;
    /** The page's file picker (Beállítások → Biztonsági mentés → Visszaállítás fájlból) waiting for a file. */
    private ValueCallback<Uri[]> fileCb = null;

    private WebView web;
    private FrameLayout root;             // holds the WebView; its padding keeps the page clear of the keyboard / side bars
    private int insTop = 0, insBottom = 0; // status bar / navigation bar height for the page (px)
    private GeolocationPermissions.Callback pendingCallback;
    private String pendingOrigin;
    private PermissionRequest pendingCamera;
    private Runnable pendingStorageJob;
    private Runnable pendingStorageFail;
    private String pendingPreciseId;

    /* ---------- satellites (GnssStatus) → window.__gnss({v,u,c:[{k,v,u,cn}]}) ---------- */
    private LocationManager lm;
    private boolean gnssWanted = false;   // the page has location tracking on
    private boolean gnssOn = false;       // callback registered
    private long gnssLast = 0;

    private final GnssStatus.Callback gnssCb = new GnssStatus.Callback() {
        @Override
        public void onSatelliteStatusChanged(GnssStatus st) {
            long now = System.currentTimeMillis();
            if (now - gnssLast < 900) return;     // at most ~1 update per second
            gnssLast = now;
            int n = st.getSatelliteCount();
            int[] vis = new int[8];
            int[] used = new int[8];
            float[] cn = new float[8];
            int tv = 0, tu = 0;
            for (int i = 0; i < n; i++) {
                int k = st.getConstellationType(i);   // 1 GPS, 2 SBAS, 3 GLONASS, 4 QZSS, 5 BeiDou, 6 Galileo, 7 NavIC
                if (k < 0 || k > 7) k = 0;
                vis[k]++;
                tv++;
                if (st.usedInFix(i)) {
                    used[k]++;
                    tu++;
                    cn[k] += st.getCn0DbHz(i);
                }
            }
            StringBuilder sb = new StringBuilder();
            sb.append("{\"v\":").append(tv).append(",\"u\":").append(tu).append(",\"c\":[");
            boolean first = true;
            for (int k = 0; k < 8; k++) {
                if (vis[k] == 0) continue;
                if (!first) sb.append(',');
                first = false;
                sb.append("{\"k\":").append(k).append(",\"v\":").append(vis[k]).append(",\"u\":").append(used[k])
                        .append(",\"cn\":").append(used[k] > 0 ? Math.round(cn[k] / used[k]) : 0).append('}');
            }
            sb.append("]}");
            final String js = "window.__gnss&&window.__gnss(" + sb + ")";
            runOnUiThread(() -> {
                if (web != null) web.evaluateJavascript(js, null);
            });
        }

        @Override
        public void onStopped() {
            runOnUiThread(() -> {
                if (web != null) web.evaluateJavascript("window.__gnss&&window.__gnss(null)", null);
            });
        }
    };

    // keeps the satellite receiver running while the page tracks the position (status callbacks need it)
    private final LocationListener keepAlive = new LocationListener() {
        @Override
        public void onLocationChanged(Location location) {
        }

        @Override
        public void onStatusChanged(String provider, int status, Bundle extras) {
        }

        @Override
        public void onProviderEnabled(String provider) {
        }

        @Override
        public void onProviderDisabled(String provider) {
        }
    };

    private void startGnss() {
        if (!gnssWanted || gnssOn) return;
        if (checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) != PackageManager.PERMISSION_GRANTED) return;
        try {
            if (lm == null) lm = (LocationManager) getSystemService(LOCATION_SERVICE);
            if (lm == null) return;
            lm.registerGnssStatusCallback(gnssCb, new Handler(Looper.getMainLooper()));
            if (lm.isProviderEnabled(LocationManager.GPS_PROVIDER)) {
                lm.requestLocationUpdates(LocationManager.GPS_PROVIDER, 1000L, 0f, keepAlive, Looper.getMainLooper());
            }
            gnssOn = true;
        } catch (SecurityException | IllegalArgumentException ignored) {
        }
    }

    private void stopGnss() {
        if (!gnssOn || lm == null) return;
        try {
            lm.unregisterGnssStatusCallback(gnssCb);
            lm.removeUpdates(keepAlive);
        } catch (Exception ignored) {
        }
        gnssOn = false;
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);

        web = new WebView(this);
        web.setBackgroundColor(0xFF0F1511);
        root = new FrameLayout(this);
        root.setBackgroundColor(0xFF0F1511);
        root.addView(web, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        setContentView(root);
        edgeToEdge();
        if (Build.VERSION.SDK_INT >= 33) {
            // Android 13+: the page's back handling (Android 16 no longer calls onBackPressed for apps targeting API 36)
            OnBackInvokedCallback cb = this::pageBack;
            getOnBackInvokedDispatcher().registerOnBackInvokedCallback(OnBackInvokedDispatcher.PRIORITY_DEFAULT, cb);
        }

        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setGeolocationEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        // OpenStreetMap tile usage policy: an app must identify itself (name/version + project URL);
        // the version is the app's own (versionName in build.gradle), so it is not one more place to update
        String ver = "";
        try {
            ver = getPackageManager().getPackageInfo(getPackageName(), 0).versionName;
        } catch (Exception ignored) {
        }
        s.setUserAgentString(s.getUserAgentString() + " UtSzelveny/" + ver + " (+https://github.com/schafler55/utszelveny)");

        web.addJavascriptInterface(new Bridge(), "AndroidBridge");

        web.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                return assetResponse(request.getUrl());
            }

            @Override
            public void onPageFinished(WebView view, String url) {
                sendInsets();   // the bar sizes arrive before the page has loaded
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                Uri uri = request.getUrl();
                if (HOST.equals(uri.getHost())) return false;
                // any other link (e.g. OpenStreetMap copyright, Google Street View) → the browser / the app that handles it
                // every failure is caught (no app for it, a file:// link that Android refuses, …): the app stays open
                try {
                    startActivity(new Intent(Intent.ACTION_VIEW, uri));
                } catch (Exception ignored) {
                }
                return true;
            }
        });

        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public void onGeolocationPermissionsShowPrompt(String origin, GeolocationPermissions.Callback callback) {
                // the location only for our own page, like the camera (security audit L4)
                Uri o = origin == null ? null : Uri.parse(origin);
                if (o == null || !"https".equals(o.getScheme()) || !HOST.equals(o.getHost())) {
                    callback.invoke(origin, false, false);
                    return;
                }
                if (hasLocationPermission()) {
                    callback.invoke(origin, true, false);
                } else {
                    pendingCallback = callback;
                    pendingOrigin = origin;
                    requestPermissions(new String[]{
                            Manifest.permission.ACCESS_FINE_LOCATION,
                            Manifest.permission.ACCESS_COARSE_LOCATION}, REQ_LOCATION);
                }
            }

            // getUserMedia() of the page (Fotó tab): only the camera, only for our own page
            @Override
            public void onPermissionRequest(final PermissionRequest request) {
                runOnUiThread(() -> handleCameraRequest(request));
            }

            @Override
            public void onPermissionRequestCanceled(PermissionRequest request) {
                if (request == pendingCamera) pendingCamera = null;
            }

            // <input type="file"> of the page (Visszaállítás fájlból): the system picker, any file type – the page
            // checks the content itself
            @Override
            public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams params) {
                if (fileCb != null) fileCb.onReceiveValue(null);
                fileCb = cb;
                Intent i = new Intent(Intent.ACTION_GET_CONTENT);
                i.addCategory(Intent.CATEGORY_OPENABLE);
                i.setType("*/*");
                try {
                    startActivityForResult(i, REQ_FILE);
                } catch (ActivityNotFoundException e) {
                    fileCb = null;
                    cb.onReceiveValue(null);
                }
                return true;
            }
        });

        // opened by a shared link: the page starts with its place (?pont=… – read by posLinkOpen like on the web)
        String link = linkQuery(getIntent());
        if (savedInstanceState != null && link == null) {
            web.restoreState(savedInstanceState);
        } else {
            web.loadUrl(START_URL + (link != null ? link : ""));
        }
    }

    /**
     * A shared link that opened the app (Android App Links): https://utszelveny.hu/app/?pont=road;pálya;km;m or
     * ?szakasz=… (the old test form ?pos= too). Only that one parameter goes on, as "?pont=…", and only with the
     * characters such a value has; the page checks the value itself. A shared saved search's name (&nev=) and note
     * (&megj=) go with it, encoded again, when they are not too long; the page cleans them. Anything else (the
     * launcher, another link) → null: the app just starts / stays as it is.
     */
    private static String linkQuery(Intent in) {
        if (in == null || !Intent.ACTION_VIEW.equals(in.getAction())) return null;
        Uri u = in.getData();
        if (u == null || !"https".equals(u.getScheme()) || !"utszelveny.hu".equals(u.getHost())) return null;
        for (String k : new String[]{"pont", "szakasz", "pos"}) {
            String v;
            try {
                v = u.getQueryParameter(k);
            } catch (Exception e) {
                return null;
            }
            if (v != null && v.length() <= 80 && v.matches("[0-9A-Za-z;,+. -]*")) {
                StringBuilder q = new StringBuilder("?" + k + "=" + Uri.encode(v, ";,+"));
                try {
                    String nev = u.getQueryParameter("nev"), megj = u.getQueryParameter("megj");
                    if (nev != null && nev.length() <= 80) q.append("&nev=").append(Uri.encode(nev));
                    if (megj != null && megj.length() <= 500) q.append("&megj=").append(Uri.encode(megj));
                } catch (Exception e) {
                    // the place alone
                }
                return q.toString();
            }
        }
        return multiQuery(u);
    }

    /**
     * Several shared items in one link: ?p=…&n=…&m=…&s=…&mm=…&n=… (p a point, s a section, mm the points of a map
     * measurement "E,N[,road,pálya];…", n / m the name and note of the one before them, g the GNSS data of a shared
     * GNSS measurement "length,start,duration[,accuracy]" after its mm). Only these keys go on, in
     * their order, each value checked like above and encoded again; at most 20 items. Nothing usable → null.
     */
    private static String multiQuery(Uri u) {
        String raw = u.getEncodedQuery();
        if (raw == null) return null;
        StringBuilder q = new StringBuilder();
        int n = 0;
        boolean last = false;   // the p / s / mm before an n / m was kept
        boolean lastMm = false; // … and it was an mm (g belongs only to that)
        for (String pair : raw.split("&")) {
            int i = pair.indexOf('=');
            if (i <= 0) continue;
            String k = pair.substring(0, i), v;
            try {
                v = Uri.decode(pair.substring(i + 1));
            } catch (Exception e) {
                continue;
            }
            boolean ok;
            if (k.equals("p") || k.equals("s") || k.equals("mm")) {
                if (n >= 20) break;
                ok = k.equals("mm") ? v.length() <= 2600 && v.matches("[0-9A-Za-z;,]*")
                        : v.length() <= 80 && v.matches("[0-9A-Za-z;,+. -]*");
                if (ok) n++;
                last = ok;
                lastMm = ok && k.equals("mm");
            } else if (k.equals("n")) {
                ok = last && v.length() <= 80;
            } else if (k.equals("m")) {
                ok = last && v.length() <= 500;
            } else if (k.equals("g")) {
                ok = lastMm && v.length() <= 40 && v.matches("[0-9,]*");
            } else {
                continue;
            }
            if (!ok) continue;
            q.append(q.length() == 0 ? "?" : "&").append(k).append('=')
                    .append(k.equals("p") || k.equals("s") || k.equals("mm") || k.equals("g") ? Uri.encode(v, ";,+") : Uri.encode(v));
        }
        return n > 0 ? q.toString() : null;
    }

    /** A link while the app is already running (singleTask): the page shows the place (posLinkOpen with the link). */
    @Override
    protected void onNewIntent(Intent intent) {
        super.onNewIntent(intent);
        setIntent(intent);
        String link = linkQuery(intent);
        if (link != null && web != null)
            web.evaluateJavascript("window.posLinkOpen&&posLinkOpen(" + JSONObject.quote(link) + ")", null);
    }

    /**
     * The app's own address: https://appassets.androidplatform.net/assets/<file> is the file of that name in the
     * APK's assets folder (index.html). This is what androidx.webkit's WebViewAssetLoader did; done here so the app
     * needs no library. Nothing of that address ever goes to the internet: a file that is not in the APK
     * (sw.js, the web app's icons) gets "404 Not Found". Every other address returns null, so the WebView loads it
     * from the network as usual (map tiles, GitHub).
     */
    private WebResourceResponse assetResponse(Uri uri) {
        if (uri == null || !"https".equals(uri.getScheme()) || !HOST.equals(uri.getHost())) return null;
        String path = uri.getPath();
        if (path != null && path.startsWith("/assets/") && !path.contains("..")) {
            String name = path.substring("/assets/".length());
            try {
                String mime = URLConnection.guessContentTypeFromName(name);
                if (mime == null) mime = name.endsWith(".html") ? "text/html" : "text/plain";
                return new WebResourceResponse(mime, null, getAssets().open(name));
            } catch (IOException ignored) {
                // no such file in the APK: answered below
            }
        }
        return new WebResourceResponse("text/plain", null, 404, "Not Found",
                Collections.<String, String>emptyMap(), new ByteArrayInputStream(new byte[0]));
    }

    private void handleCameraRequest(PermissionRequest request) {
        boolean video = false;
        for (String r : request.getResources()) {
            if (PermissionRequest.RESOURCE_VIDEO_CAPTURE.equals(r)) video = true;
        }
        Uri origin = request.getOrigin();
        if (!video || origin == null || !HOST.equals(origin.getHost())) {
            request.deny();
            return;
        }
        if (checkSelfPermission(Manifest.permission.CAMERA) == PackageManager.PERMISSION_GRANTED) {
            request.grant(new String[]{PermissionRequest.RESOURCE_VIDEO_CAPTURE});
        } else {
            if (pendingCamera != null) pendingCamera.deny();
            pendingCamera = request;
            requestPermissions(new String[]{Manifest.permission.CAMERA}, REQ_CAMERA);
        }
    }

    private boolean hasLocationPermission() {
        return checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) == PackageManager.PERMISSION_GRANTED
                || checkSelfPermission(Manifest.permission.ACCESS_COARSE_LOCATION) == PackageManager.PERMISSION_GRANTED;
    }

    @Override
    public void onRequestPermissionsResult(int requestCode, String[] permissions, int[] grantResults) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults);
        boolean granted = grantResults.length > 0 && grantResults[0] == PackageManager.PERMISSION_GRANTED;
        if (requestCode == REQ_LOCATION && pendingCallback != null) {
            pendingCallback.invoke(pendingOrigin, hasLocationPermission(), false);
            pendingCallback = null;
            pendingOrigin = null;
            startGnss();
        } else if (requestCode == REQ_CAMERA && pendingCamera != null) {
            if (granted) pendingCamera.grant(new String[]{PermissionRequest.RESOURCE_VIDEO_CAPTURE});
            else pendingCamera.deny();
            pendingCamera = null;
        } else if (requestCode == REQ_PRECISE) {
            String id = pendingPreciseId;
            pendingPreciseId = null;
            boolean fine = checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) == PackageManager.PERMISSION_GRANTED;
            if (fine) startGnss();
            if (id != null) done(id, fine, "", "");
        } else if (requestCode == REQ_STORAGE) {
            Runnable job = granted ? pendingStorageJob : pendingStorageFail;
            pendingStorageJob = null;
            pendingStorageFail = null;
            if (job != null) job.run();
        }
    }

    /* ---------- JS bridge: window.AndroidBridge ---------- */

    /** Sends the result of a bridge call back to the page: window.__nativeDone(id, ok, msg, uri). */
    private void done(String id, boolean ok, String msg, String uri) {
        final String js = "window.__nativeDone&&window.__nativeDone(" + JSONObject.quote(id) + "," + ok + ","
                + JSONObject.quote(msg == null ? "" : msg) + "," + JSONObject.quote(uri == null ? "" : uri) + ")";
        runOnUiThread(() -> {
            if (web != null) web.evaluateJavascript(js, null);
        });
    }

    /** Status and navigation bar colours for the page theme (Material 3 surface colours). */
    @SuppressWarnings("deprecation")
    private void applyBars(boolean light) {
        barsLight = light;
        if (hudOn) return;   // HUD mode: bars stay hidden and black; restored on exit
        android.view.Window w = getWindow();
        int bg = light ? 0xFFE5EBE4 : 0xFF0F1511;
        if (root != null) root.setBackgroundColor(bg);
        if (Build.VERSION.SDK_INT >= 30) {
            // edge to edge: the bars are transparent over the page, only their icons follow the theme
            if (web != null) web.setBackgroundColor(bg);
            int lightBars = WindowInsetsController.APPEARANCE_LIGHT_STATUS_BARS | WindowInsetsController.APPEARANCE_LIGHT_NAVIGATION_BARS;
            WindowInsetsController c = w.getInsetsController();
            if (c != null) c.setSystemBarsAppearance(light ? lightBars : 0, lightBars);
            return;
        }
        w.setStatusBarColor(light ? 0xFFE5EBE4 : 0xFF0F1511);
        w.setNavigationBarColor(light ? 0xFFE5EBE4 : 0xFF1B211D);
        if (web != null) web.setBackgroundColor(light ? 0xFFE5EBE4 : 0xFF0F1511);
        android.view.View d = w.getDecorView();
        int bits = android.view.View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR | android.view.View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR;
        int f = d.getSystemUiVisibility();
        d.setSystemUiVisibility(light ? (f | bits) : (f & ~bits));
    }

    /* ---------- HUD mode: full screen, black bars, max brightness, rotation locked ---------- */
    private boolean barsLight = false;
    private boolean hudOn = false;
    private boolean hudMax = false;

    @SuppressWarnings("deprecation")
    private void applyHud() {
        android.view.Window w = getWindow();
        WindowManager.LayoutParams lp = w.getAttributes();
        lp.screenBrightness = hudOn && hudMax ? 1f : WindowManager.LayoutParams.BRIGHTNESS_OVERRIDE_NONE;
        w.setAttributes(lp);
        if (Build.VERSION.SDK_INT >= 30) {
            WindowInsetsController c = w.getInsetsController();
            if (hudOn) {
                if (web != null) web.setBackgroundColor(0xFF000000);
                if (root != null) root.setBackgroundColor(0xFF000000);
                if (c != null) {
                    c.setSystemBarsBehavior(WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
                    c.hide(WindowInsets.Type.systemBars());
                }
                setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_LOCKED);
            } else {
                if (c != null) c.show(WindowInsets.Type.systemBars());
                setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_UNSPECIFIED);
                applyBars(barsLight);
            }
            return;
        }
        android.view.View d = w.getDecorView();
        int imm = android.view.View.SYSTEM_UI_FLAG_FULLSCREEN
                | android.view.View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                | android.view.View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
                | android.view.View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                | android.view.View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN
                | android.view.View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION;
        int f = d.getSystemUiVisibility();
        if (hudOn) {
            w.setStatusBarColor(0xFF000000);
            w.setNavigationBarColor(0xFF000000);
            if (web != null) web.setBackgroundColor(0xFF000000);
            d.setSystemUiVisibility(f | imm);
            // a phone lying flat rotates at random; the page turns the picture itself
            setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_LOCKED);
        } else {
            d.setSystemUiVisibility(f & ~imm);
            setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_UNSPECIFIED);
            applyBars(barsLight);
        }
    }

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus && hudOn) applyHud();   // immersive mode is lost after dialogs / the notification shade
    }

    /* ---------- volume keys as the shutter while the Fotó camera is live (set by the page) ---------- */
    private volatile boolean volShutter = false;

    @Override
    public boolean dispatchKeyEvent(KeyEvent e) {
        int k = e.getKeyCode();
        if (volShutter && web != null && (k == KeyEvent.KEYCODE_VOLUME_UP || k == KeyEvent.KEYCODE_VOLUME_DOWN)) {
            // one photo per press (no burst when held); the key is consumed: no volume change, no volume panel
            if (e.getAction() == KeyEvent.ACTION_DOWN && e.getRepeatCount() == 0)
                web.evaluateJavascript("window.__volShot&&window.__volShot()", null);
            return true;
        }
        return super.dispatchKeyEvent(e);
    }

    private class Bridge {
        /** True when the app was installed (or last updated) by Google Play: then Play updates it, not the page. */
        @JavascriptInterface
        public boolean fromPlay() {
            return "com.android.vending".equals(installer());
        }

        /** First-start notice → Kilépés: closes the app (and removes it from the recent apps list). */
        @JavascriptInterface
        public void exitApp() {
            runOnUiThread(() -> finishAndRemoveTask());
        }

        /** Fotó page: camera live and the option on → the volume keys take the photo. */
        @JavascriptInterface
        public void setVolShutter(final boolean on) {
            volShutter = on;
        }

        /** Képernyő ébren tartása switch (and HUD mode): keep the screen on, on every page of the app. */
        @JavascriptInterface
        public void setKeepScreen(final boolean on) {
            runOnUiThread(() -> {
                if (on) getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
                else getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
            });
        }

        /** HUD mode on / off; max = full screen brightness while it is on. */
        @JavascriptInterface
        public void setHud(final boolean on, final boolean max) {
            runOnUiThread(() -> {
                hudOn = on;
                hudMax = max;
                applyHud();
            });
        }

        /** Long press on a coordinate: copies the text to the system clipboard (label = "WGS84" / "EOV"). */
        @JavascriptInterface
        public void copyText(final String label, final String text) {
            // on the UI thread: the clipboard service may create a Handler, which needs a Looper
            runOnUiThread(() -> {
                try {
                    ClipboardManager cm = (ClipboardManager) getSystemService(CLIPBOARD_SERVICE);
                    if (cm != null) cm.setPrimaryClip(ClipData.newPlainText(label, text));
                } catch (Exception ignored) {
                }
            });
        }

        /**
         * Tap on the empty Névjegy → kézi pozíció field: the clipboard's text, so a copied coordinate can be pasted
         * ("" when there is none). Read on the UI thread (the clipboard service may need a Looper); waits at most 1 s.
         */
        @JavascriptInterface
        public String readText() {
            final String[] out = {""};
            final java.util.concurrent.CountDownLatch done = new java.util.concurrent.CountDownLatch(1);
            runOnUiThread(() -> {
                try {
                    ClipboardManager cm = (ClipboardManager) getSystemService(CLIPBOARD_SERVICE);
                    ClipData c = cm != null ? cm.getPrimaryClip() : null;
                    if (c != null && c.getItemCount() > 0) {
                        CharSequence t = c.getItemAt(0).coerceToText(MainActivity.this);
                        if (t != null) out[0] = t.toString();
                    }
                } catch (Exception ignored) {
                }
                done.countDown();
            });
            try {
                done.await(1, java.util.concurrent.TimeUnit.SECONDS);
            } catch (InterruptedException ignored) {
            }
            return out[0];
        }

        /**
         * "Megosztás" of a road place: the system share sheet with plain text (the place, an ÚtSzelvény link and a
         * Google Maps link); title = the share sheet's title. No subject: some apps would put it in front of the text.
         */
        @JavascriptInterface
        public void shareText(final String text, final String title) {
            runOnUiThread(() -> {
                try {
                    Intent send = new Intent(Intent.ACTION_SEND);
                    send.setType("text/plain");
                    send.putExtra(Intent.EXTRA_TEXT, text);
                    startActivity(Intent.createChooser(send, title == null || title.isEmpty() ? null : title));
                } catch (Exception ignored) {
                }
            });
        }

        /** The page switched between the dark and light theme ("dark" / "light"). */
        @JavascriptInterface
        public void setTheme(final String theme) {
            runOnUiThread(() -> applyBars("light".equals(theme)));
        }

        /** Saves a base64 file: image/* → the photo folder (default DCIM/ÚtSzelvény, see setPhotoDir), anything else → Download. */
        @JavascriptInterface
        public void saveFile(final String b64, final String name, final String mime, final String id) {
            // returns at once: decoding and writing run on a worker thread (the page waits for this call otherwise)
            final Runnable job = () -> new Thread(() -> {
                final byte[] data;
                try {
                    data = Base64.decode(b64, Base64.DEFAULT);
                } catch (IllegalArgumentException e) {
                    done(id, false, "bad_data", "");
                    return;
                }
                try {
                    Uri u = writeFile(data, safeName(name), mime);
                    done(id, true, "", u.toString());
                } catch (Exception e) {
                    done(id, false, String.valueOf(e.getMessage()), "");
                }
            }).start();
            if (Build.VERSION.SDK_INT >= 29
                    || checkSelfPermission(Manifest.permission.WRITE_EXTERNAL_STORAGE) == PackageManager.PERMISSION_GRANTED) {
                job.run();
                return;
            }
            // Android 8–9: storage permission needed for the public folders
            runOnUiThread(() -> {
                if (pendingStorageJob != null) {
                    done(id, false, "perm_busy", "");
                    return;
                }
                pendingStorageJob = job;
                pendingStorageFail = () -> done(id, false, "perm_storage", "");
                requestPermissions(new String[]{Manifest.permission.WRITE_EXTERNAL_STORAGE}, REQ_STORAGE);
            });
        }

        /** Photo folder: dcim = DCIM/ÚtSzelvény (default), pictures = Pictures/ÚtSzelvény, custom = folder picked with pickPhotoDir. */
        @JavascriptInterface
        public void setPhotoDir(String key) {
            prefs().edit().putString("photoDir", key == null ? "dcim" : key).apply();
        }

        /** Document id of the picked folder ("primary:DCIM/Munka"; the page makes the name), "" when none (or its permission is gone). */
        @JavascriptInterface
        public String photoDirLabel() {
            Uri t = photoTree();
            return t == null ? "" : treeId(t);
        }

        /** False when location is allowed only as "approximate" (Android 12+); true when precise, or not allowed at all. */
        @JavascriptInterface
        public boolean preciseLocation() {
            return checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) == PackageManager.PERMISSION_GRANTED
                    || checkSelfPermission(Manifest.permission.ACCESS_COARSE_LOCATION) != PackageManager.PERMISSION_GRANTED;
        }

        /** Asks for precise location again (Android shows "change to precise location"); ok = precise now, via __nativeDone. */
        @JavascriptInterface
        public void requestPrecise(final String id) {
            runOnUiThread(() -> {
                if (pendingPreciseId != null) done(pendingPreciseId, false, "perm_busy", "");
                pendingPreciseId = id;
                requestPermissions(new String[]{
                        Manifest.permission.ACCESS_FINE_LOCATION,
                        Manifest.permission.ACCESS_COARSE_LOCATION}, REQ_PRECISE);
            });
        }

        /** Opens the Android folder picker; the result comes back via __nativeDone (msg = folder name). */
        @JavascriptInterface
        public void pickPhotoDir(final String id) {
            runOnUiThread(() -> {
                if (pendingTreeId != null) {
                    done(id, false, "picker_open", "");
                    return;
                }
                try {
                    Intent i = new Intent(Intent.ACTION_OPEN_DOCUMENT_TREE);
                    i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION | Intent.FLAG_GRANT_WRITE_URI_PERMISSION
                            | Intent.FLAG_GRANT_PERSISTABLE_URI_PERMISSION);
                    pendingTreeId = id;
                    startActivityForResult(i, REQ_TREE);
                } catch (ActivityNotFoundException e) {
                    pendingTreeId = null;
                    done(id, false, "no_picker", "");
                }
            });
        }

        /** The page started / stopped location tracking: satellite status on / off. */
        @JavascriptInterface
        public void gnssStart() {
            runOnUiThread(() -> {
                gnssWanted = true;
                startGnss();
            });
        }

        @JavascriptInterface
        public void gnssStop() {
            runOnUiThread(() -> {
                gnssWanted = false;
                stopGnss();
            });
        }

        /* Videó: the page opens a file, sends a piece every second and closes it (one worker thread keeps the order) */

        /** Whether video can be saved: Android 10+ (before that the shared folders work in another way). */
        @JavascriptInterface
        public boolean hasVideo() {
            return Build.VERSION.SDK_INT >= 29;
        }

        @JavascriptInterface
        public void vidOpen(final String name, final String id) {
            vidJob(id, () -> {
                vidShut();
                vidUri = createVideo(safeName(name));
                vidOut = getContentResolver().openOutputStream(vidUri);
                if (vidOut == null) throw new IOException("write");
            });
        }

        @JavascriptInterface
        public void vidWrite(final String b64, final String id) {
            vidJob(id, () -> {
                if (vidOut == null) throw new IOException("write");
                try {
                    vidOut.write(Base64.decode(b64, Base64.DEFAULT));
                } catch (IOException e) {
                    throw new IOException("write");   // e.g. the storage is full
                }
            });
        }

        /** Closes the video. free: places (comma-separated) of the boxes that the index at the end replaces, "" = none. */
        @JavascriptInterface
        public void vidClose(final String free, final String id) {
            vidJob(id, () -> {
                vidShut();
                if (free.isEmpty()) return;
                try (ParcelFileDescriptor fd = getContentResolver().openFileDescriptor(vidUri, "rw");
                     FileOutputStream os = new FileOutputStream(fd.getFileDescriptor());
                     FileChannel ch = os.getChannel()) {
                    for (String at : free.split(",")) {
                        ch.write(ByteBuffer.wrap(new byte[]{'f', 'r', 'e', 'e'}), Long.parseLong(at) + 4);
                    }
                }
            });
        }

        /** Plays a saved video in the phone's own player. */
        @JavascriptInterface
        public void openFile(final String uri, final String mime, final String id) {
            runOnUiThread(() -> {
                try {
                    startActivity(new Intent(Intent.ACTION_VIEW).setDataAndType(Uri.parse(uri), mime)
                            .addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION));
                    done(id, true, "", uri);
                } catch (Exception e) {
                    done(id, false, String.valueOf(e.getMessage()), "");
                }
            });
        }

        /** Opens the Android share sheet for a file saved before (content:// uri from saveFile); title from the page. */
        @JavascriptInterface
        public void shareFile(final String uri, final String mime, final String title, final String id) {
            runOnUiThread(() -> {
                try {
                    Intent send = new Intent(Intent.ACTION_SEND);
                    send.setType(mime);
                    send.putExtra(Intent.EXTRA_STREAM, Uri.parse(uri));
                    send.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
                    Intent chooser = Intent.createChooser(send, title == null || title.isEmpty() ? null : title);
                    chooser.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
                    startActivity(chooser);
                    done(id, true, "", uri);
                } catch (Exception e) {
                    done(id, false, String.valueOf(e.getMessage()), "");
                }
            });
        }
    }

    /* ---------- video file ---------- */
    private interface VidStep {
        void run() throws IOException;
    }

    private final ExecutorService vidThread = Executors.newSingleThreadExecutor();
    private OutputStream vidOut;
    private Uri vidUri;

    private void vidJob(String id, VidStep step) {
        vidThread.execute(() -> {
            try {
                step.run();
                done(id, true, "", String.valueOf(vidUri));
            } catch (Exception e) {
                done(id, false, String.valueOf(e.getMessage()), "");
            }
        });
    }

    private void vidShut() throws IOException {
        OutputStream os = vidOut;
        vidOut = null;
        if (os != null) os.close();
    }

    /** An empty video in the photo folder. Not marked as pending: it stays in the gallery if the app dies while recording. */
    private Uri createVideo(String name) throws IOException {
        String key = prefs().getString("photoDir", "dcim");
        Uri tree = "custom".equals(key) ? photoTree() : null;
        Uri u;
        if (tree != null) {
            u = DocumentsContract.createDocument(getContentResolver(), DocumentsContract.buildDocumentUriUsingTree(tree,
                    DocumentsContract.getTreeDocumentId(tree)), "video/mp4", name);
        } else {
            ContentValues v = new ContentValues();
            v.put(MediaStore.MediaColumns.DISPLAY_NAME, name);
            v.put(MediaStore.MediaColumns.MIME_TYPE, "video/mp4");
            v.put(MediaStore.MediaColumns.RELATIVE_PATH, ("pictures".equals(key) ? Environment.DIRECTORY_PICTURES
                    : Environment.DIRECTORY_DCIM) + "/" + FOLDER);
            u = getContentResolver().insert(MediaStore.Video.Media.getContentUri(MediaStore.VOLUME_EXTERNAL_PRIMARY), v);
        }
        if (u == null) throw new IOException("create");
        return u;
    }

    /* ---------- photo folder ---------- */
    private String pendingTreeId = null;

    private SharedPreferences prefs() {
        return getSharedPreferences("utszelveny", MODE_PRIVATE);
    }

    /** The picked folder, if the app still holds write permission to it. */
    private Uri photoTree() {
        String t = prefs().getString("photoTree", "");
        if (t.isEmpty()) return null;
        Uri u = Uri.parse(t);
        for (android.content.UriPermission p : getContentResolver().getPersistedUriPermissions()) {
            if (p.getUri().equals(u) && p.isWritePermission()) return u;
        }
        return null;
    }

    /** The folder's document id, e.g. "primary:DCIM/Munka" or "1234-5678:Fotók"; "*" when it cannot be read. */
    private static String treeId(Uri tree) {
        try {
            String d = DocumentsContract.getTreeDocumentId(tree);
            return d == null || d.isEmpty() ? "*" : d;
        } catch (Exception e) {
            return "*";
        }
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode == REQ_FILE) {
            Uri u = resultCode == RESULT_OK && data != null ? data.getData() : null;
            if (fileCb != null) fileCb.onReceiveValue(u != null ? new Uri[]{u} : null);
            fileCb = null;
            return;
        }
        if (requestCode != REQ_TREE) return;
        String id = pendingTreeId;
        pendingTreeId = null;
        if (id == null) return;
        Uri tree = resultCode == RESULT_OK && data != null ? data.getData() : null;
        if (tree == null) {
            done(id, false, "", "");   // cancelled: the page keeps the previous choice
            return;
        }
        int fl = Intent.FLAG_GRANT_READ_URI_PERMISSION | Intent.FLAG_GRANT_WRITE_URI_PERMISSION;
        try {
            getContentResolver().takePersistableUriPermission(tree, fl);
            String old = prefs().getString("photoTree", "");
            if (!old.isEmpty() && !old.equals(tree.toString())) {
                try {
                    getContentResolver().releasePersistableUriPermission(Uri.parse(old), fl);
                } catch (Exception ignored) {
                }
            }
            prefs().edit().putString("photoTree", tree.toString()).putString("photoDir", "custom").apply();
            done(id, true, treeId(tree), tree.toString());
        } catch (Exception e) {
            done(id, false, String.valueOf(e.getMessage()), "");
        }
    }

    /** Writes into the folder picked with the Android folder picker. */
    private Uri writeTree(Uri tree, byte[] data, String name, String mime) throws IOException {
        ContentResolver cr = getContentResolver();
        Uri doc;
        try {
            Uri dir = DocumentsContract.buildDocumentUriUsingTree(tree, DocumentsContract.getTreeDocumentId(tree));
            doc = DocumentsContract.createDocument(cr, dir, mime, name);
        } catch (Exception e) {
            throw new IOException("tree_gone");
        }
        if (doc == null) throw new IOException("tree_create");
        try (OutputStream os = cr.openOutputStream(doc)) {
            if (os == null) throw new IOException("write");
            os.write(data);
        } catch (IOException e) {
            try {
                DocumentsContract.deleteDocument(cr, doc);
            } catch (Exception ignored) {
            }
            throw e;
        }
        return doc;
    }

    private static String safeName(String n) {
        String s = n == null ? "" : n.replaceAll("[\\\\/:*?\"<>|]", "_").trim();
        return s.isEmpty() ? "UtSzelveny_" + System.currentTimeMillis() : s;
    }

    private Uri writeFile(byte[] data, String name, String mime) throws IOException {
        boolean image = mime != null && mime.startsWith("image/");
        // photos: folder chosen in the Fotó settings (default and any other key, e.g. an old "camera" choice: DCIM/ÚtSzelvény);
        // anything else (CSV): Download
        String key = image ? prefs().getString("photoDir", "dcim") : "";
        if ("custom".equals(key)) {
            Uri tree = photoTree();
            if (tree != null) return writeTree(tree, data, name, mime);
            key = "dcim";
        }
        String base = !image ? Environment.DIRECTORY_DOWNLOADS
                : "pictures".equals(key) ? Environment.DIRECTORY_PICTURES : Environment.DIRECTORY_DCIM;
        String sub = image ? FOLDER : "";
        if (Build.VERSION.SDK_INT >= 29) {
            ContentResolver cr = getContentResolver();
            Uri coll = image
                    ? MediaStore.Images.Media.getContentUri(MediaStore.VOLUME_EXTERNAL_PRIMARY)
                    : MediaStore.Downloads.getContentUri(MediaStore.VOLUME_EXTERNAL_PRIMARY);
            ContentValues v = new ContentValues();
            v.put(MediaStore.MediaColumns.DISPLAY_NAME, name);
            v.put(MediaStore.MediaColumns.MIME_TYPE, mime);
            v.put(MediaStore.MediaColumns.RELATIVE_PATH, sub.isEmpty() ? base : base + "/" + sub);
            v.put(MediaStore.MediaColumns.IS_PENDING, 1);
            Uri uri = cr.insert(coll, v);
            if (uri == null) throw new IOException("create");
            try (OutputStream os = cr.openOutputStream(uri)) {
                if (os == null) throw new IOException("write");
                os.write(data);
            } catch (IOException e) {
                cr.delete(uri, null, null);
                throw e;
            }
            v.clear();
            v.put(MediaStore.MediaColumns.IS_PENDING, 0);
            cr.update(uri, v, null, null);
            return uri;
        }
        // Android 8–9: public folder + media scanner (gives a shareable content:// uri)
        File dir = sub.isEmpty() ? Environment.getExternalStoragePublicDirectory(base) : new File(Environment.getExternalStoragePublicDirectory(base), sub);
        if (!dir.isDirectory() && !dir.mkdirs()) throw new IOException("mkdir");
        File f = new File(dir, name);
        int dot = name.lastIndexOf('.');
        for (int i = 1; f.exists(); i++) {
            f = new File(dir, dot > 0 ? name.substring(0, dot) + " (" + i + ")" + name.substring(dot) : name + " (" + i + ")");
        }
        try (FileOutputStream os = new FileOutputStream(f)) {
            os.write(data);
        }
        final Uri[] out = new Uri[1];
        final CountDownLatch latch = new CountDownLatch(1);
        MediaScannerConnection.scanFile(this, new String[]{f.getAbsolutePath()}, new String[]{mime},
                (path, uri) -> {
                    out[0] = uri;
                    latch.countDown();
                });
        try {
            latch.await(5, TimeUnit.SECONDS);
        } catch (InterruptedException ignored) {
        }
        if (out[0] == null) throw new IOException("scan:" + f.getAbsolutePath());
        return out[0];
    }

    /** Back button: the page closes its topmost layer first (photo viewer, settings, map panel, other tab); the app closes only on the Pozíció page. */
    private void pageBack() {
        if (web == null) {
            leave();
            return;
        }
        web.evaluateJavascript("(window.__back&&window.__back())?1:0", v -> {
            if ("1".equals(v)) return;
            if (web != null && web.canGoBack()) web.goBack();
            else leave();
        });
    }

    /** Nothing left to close: Android 13+ sends the app to the background (as Android 12+ does for a back press on
     *  the home screen app's last page); older Android closes it as before. */
    @SuppressWarnings("deprecation")
    private void leave() {
        if (Build.VERSION.SDK_INT >= 33) moveTaskToBack(true);
        else super.onBackPressed();
    }

    /** Android 8–12 (Android 13+ uses the OnBackInvokedCallback registered in onCreate). */
    @Override
    @SuppressWarnings("deprecation")
    public void onBackPressed() {
        pageBack();
    }

    /** Edge to edge on Android 11+: draw behind the status and navigation bars and tell the page their sizes. */
    @SuppressWarnings("deprecation")
    private void edgeToEdge() {
        if (Build.VERSION.SDK_INT < 30) return;   // Android 8–10: the bars stay solid, coloured by applyBars
        android.view.Window w = getWindow();
        w.setDecorFitsSystemWindows(false);
        w.setStatusBarColor(0x00000000);          // Android 11–14 (Android 15+ ignores the colours, bars are always transparent)
        w.setNavigationBarColor(0x00000000);      // 3-button navigation still gets the system's see-through backdrop
        root.setOnApplyWindowInsetsListener((v, ins) -> {
            Insets bars = ins.getInsets(WindowInsets.Type.systemBars() | WindowInsets.Type.displayCutout());
            Insets ime = ins.getInsets(WindowInsets.Type.ime());
            boolean kb = ime.bottom > bars.bottom;   // keyboard open: the WebView ends above it (no adjustResize when edge to edge)
            v.setPadding(bars.left, 0, bars.right, kb ? ime.bottom : 0);
            insTop = bars.top;
            insBottom = kb ? 0 : bars.bottom;
            sendInsets();
            return WindowInsets.CONSUMED;
        });
    }

    /** Status / navigation bar heights → CSS variables --sat / --sab of the page (CSS px). */
    private void sendInsets() {
        if (web == null || Build.VERSION.SDK_INT < 30) return;
        float d = getResources().getDisplayMetrics().density;
        String js = "(function(s){s.setProperty('--sat','" + Math.round(insTop / d) + "px');s.setProperty('--sab','"
                + Math.round(insBottom / d) + "px')})(document.documentElement.style)";
        web.evaluateJavascript(js, null);
    }

    /** Package that installed (or last updated) this app, e.g. com.android.vending for Google Play; null if unknown. */
    @SuppressWarnings("deprecation")
    private String installer() {
        try {
            if (Build.VERSION.SDK_INT >= 30)
                return getPackageManager().getInstallSourceInfo(getPackageName()).getInstallingPackageName();
            return getPackageManager().getInstallerPackageName(getPackageName());
        } catch (Exception e) {
            return null;
        }
    }

    @Override
    protected void onSaveInstanceState(Bundle outState) {
        super.onSaveInstanceState(outState);
        if (web != null) web.saveState(outState);
    }

    @Override
    protected void onResume() {
        super.onResume();
        if (hudOn) applyHud();
        if (web != null) {
            web.onResume();
            web.evaluateJavascript("window.__appResume&&window.__appResume()", null);
        }
        startGnss();
    }

    @Override
    protected void onPause() {
        stopGnss();
        if (web != null) {
            // release the camera while the app is in the background
            web.evaluateJavascript("window.__appPause&&window.__appPause()", null);
            web.onPause();
        }
        super.onPause();
    }

    @Override
    protected void onDestroy() {
        if (web != null) {
            web.destroy();
            web = null;
        }
        super.onDestroy();
    }
}
