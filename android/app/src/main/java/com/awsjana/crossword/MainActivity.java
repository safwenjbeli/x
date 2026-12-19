package com.awsjana.crossword;

import android.os.Bundle;
import android.webkit.WebView;
import androidx.activity.OnBackPressedCallback;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
    @Override
    public void onCreate(Bundle savedInstanceState) {
        registerPlugin(AJNativePlugin.class);
        super.onCreate(savedInstanceState);

        // Back button: go back one screen (puzzle -> map -> levels); leave the app only from the main map.
        getOnBackPressedDispatcher().addCallback(this, new OnBackPressedCallback(true) {
            @Override
            public void handleOnBackPressed() {
                WebView w = getBridge() != null ? getBridge().getWebView() : null;
                if (w == null) { moveTaskToBack(true); return; }
                w.evaluateJavascript("(window.ajBack&&window.ajBack())?'1':'0'", r -> {
                    if (r == null || !r.contains("1")) moveTaskToBack(true);
                });
            }
        });
    }
}
