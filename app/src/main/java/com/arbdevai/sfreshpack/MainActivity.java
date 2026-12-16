package com.arbdevai.sfreshpack;

import android.app.Activity;
import android.os.Bundle;
import android.widget.TextView;

/** Dashboard stub (Bagian 1). Preview grid lands in Bagian 3. */
public class MainActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        TextView tv = new TextView(this);
        tv.setText("S Fresh Pack");
        tv.setTextSize(24);
        tv.setPadding(48, 48, 48, 48);
        setContentView(tv);
    }
}
