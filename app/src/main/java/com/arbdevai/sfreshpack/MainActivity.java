package com.arbdevai.sfreshpack;

import android.app.Activity;
import android.content.ComponentName;
import android.content.Intent;
import android.graphics.BitmapFactory;
import android.graphics.Color;
import android.graphics.Typeface;
import android.net.Uri;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.BaseAdapter;
import android.widget.Button;
import android.widget.GridView;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.TextView;
import android.widget.Toast;

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.util.ArrayList;
import java.util.List;

/**
 * S Fresh Pack dashboard: preview grid, apply, update, about.
 * No permissions: applying opens SLauncher settings (there is no public
 * apply intent; the user picks the pack there), update opens the GitHub
 * Releases page in the browser instead of fetching in-app, so the pack
 * needs no INTERNET permission.
 */
public class MainActivity extends Activity {

    private static final String RELEASES_URL =
            "https://github.com/arbdevai/sfresh-pack/releases";
    private static final int BG = Color.rgb(18, 18, 22);
    private static final int TEXT = Color.rgb(245, 245, 247);
    private static final int MUTED = Color.rgb(170, 170, 180);
    private static final int ACCENT = Color.rgb(34, 197, 94);

    private final List<String[]> icons = new ArrayList<>(); // drawable, name, category

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        loadIconList();

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setBackgroundColor(BG);
        int pad = dp(16);
        root.setPadding(pad, pad, pad, pad);

        TextView title = text("S Fresh Pack", 26, TEXT, true);
        root.addView(title);
        root.addView(text(icons.size() + " ikon gelombang 1 • squircle gradasi jenuh, "
                + "glyph putih tebal, bayangan panjang • tanpa izin apa pun",
                13, MUTED, false));

        Button apply = button("Terapkan ke SLauncher");
        apply.setOnClickListener(v -> applyToSLauncher());
        root.addView(apply, margins(12, 6));
        root.addView(text("Membuka Pengaturan SLauncher. Pilih: Tampilan → Paket ikon "
                + "→ S Fresh Pack. (SLauncher tidak punya intent terapkan publik, "
                + "jadi pack tidak bisa memasang dirinya sendiri.)", 12, MUTED, false));

        Button update = button("Cek update (GitHub Releases)");
        update.setOnClickListener(v -> openReleases());
        root.addView(update, margins(12, 6));
        root.addView(text("Pack ini sengaja tanpa izin INTERNET, jadi cek update "
                + "membuka halaman Releases di browser. Unduh APK terbaru dari sana "
                + "dan pasang di atas versi ini (tanda tangan sama). Versi terpasang: "
                + versionName(), 12, MUTED, false));

        GridView grid = new GridView(this);
        grid.setNumColumns(4);
        grid.setVerticalSpacing(dp(10));
        grid.setHorizontalSpacing(dp(10));
        grid.setPadding(0, dp(16), 0, dp(16));
        grid.setAdapter(new IconAdapter());
        root.addView(grid, new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f));

        root.addView(text("Tentang: semua ikon digambar sendiri sebagai vektor "
                + "(master SVG di repo, PNG 512 dirender dari SVG itu). Nama aplikasi "
                + "hanya untuk pemetaan; logo dan merek adalah milik pemiliknya "
                + "masing-masing, pack ini tidak berafiliasi dengan mereka. "
                + "Permintaan penghapusan: buka issue di repo GitHub arbdevai/sfresh-pack.",
                12, MUTED, false));

        setContentView(root);
    }

    private void applyToSLauncher() {
        Intent intent = new Intent();
        intent.setComponent(new ComponentName(
                "com.arbdevai.slauncher",
                "com.arbdevai.slauncher.settings.SLauncherSettingsActivity"));
        try {
            startActivity(intent);
        } catch (Exception e) {
            Toast.makeText(this,
                    "SLauncher tidak ditemukan. Terapkan manual: Pengaturan "
                            + "launcher → Paket ikon → S Fresh Pack",
                    Toast.LENGTH_LONG).show();
        }
    }

    private void openReleases() {
        try {
            startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(RELEASES_URL)));
        } catch (Exception e) {
            Toast.makeText(this, RELEASES_URL, Toast.LENGTH_LONG).show();
        }
    }

    private String versionName() {
        try {
            return getPackageManager().getPackageInfo(getPackageName(), 0).versionName;
        } catch (Exception e) {
            return "?";
        }
    }

    private void loadIconList() {
        try (BufferedReader r = new BufferedReader(
                new InputStreamReader(getAssets().open("icons.txt")))) {
            String line;
            while ((line = r.readLine()) != null) {
                String[] parts = line.split("\t");
                if (parts.length >= 2) {
                    icons.add(parts);
                }
            }
        } catch (Exception ignored) {
            // Preview is best-effort; the pack mapping does not depend on it.
        }
    }

    private class IconAdapter extends BaseAdapter {
        @Override public int getCount() { return icons.size(); }
        @Override public Object getItem(int i) { return icons.get(i); }
        @Override public long getItemId(int i) { return i; }

        @Override
        public View getView(int i, View convert, ViewGroup parent) {
            LinearLayout cell;
            ImageView img;
            TextView label;
            if (convert instanceof LinearLayout) {
                cell = (LinearLayout) convert;
                img = (ImageView) cell.getChildAt(0);
                label = (TextView) cell.getChildAt(1);
            } else {
                cell = new LinearLayout(MainActivity.this);
                cell.setOrientation(LinearLayout.VERTICAL);
                cell.setGravity(Gravity.CENTER_HORIZONTAL);
                img = new ImageView(MainActivity.this);
                int size = dp(64);
                cell.addView(img, new LinearLayout.LayoutParams(size, size));
                label = text("", 11, MUTED, false);
                label.setGravity(Gravity.CENTER);
                label.setMaxLines(1);
                cell.addView(label);
            }
            String[] item = icons.get(i);
            int id = getResources().getIdentifier(item[0], "drawable", getPackageName());
            if (id != 0) {
                // Icons ship 512px for launcher sharpness; decode sampled
                // (128px) for the 64dp preview cells to save memory.
                BitmapFactory.Options opts = new BitmapFactory.Options();
                opts.inSampleSize = 4;
                img.setImageBitmap(BitmapFactory.decodeResource(getResources(), id, opts));
            } else {
                img.setImageDrawable(null);
            }
            label.setText(item[1]);
            return cell;
        }
    }

    private TextView text(String s, int sp, int color, boolean bold) {
        TextView tv = new TextView(this);
        tv.setText(s);
        tv.setTextSize(sp);
        tv.setTextColor(color);
        if (bold) {
            tv.setTypeface(Typeface.DEFAULT_BOLD);
        }
        return tv;
    }

    private Button button(String s) {
        Button b = new Button(this);
        b.setText(s);
        b.setTextColor(Color.WHITE);
        b.setBackgroundColor(ACCENT);
        b.setAllCaps(false);
        return b;
    }

    private LinearLayout.LayoutParams margins(int top, int bottom) {
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT,
                ViewGroup.LayoutParams.WRAP_CONTENT);
        lp.topMargin = dp(top);
        lp.bottomMargin = dp(bottom);
        return lp;
    }

    private int dp(int v) {
        return Math.round(v * getResources().getDisplayMetrics().density);
    }
}
