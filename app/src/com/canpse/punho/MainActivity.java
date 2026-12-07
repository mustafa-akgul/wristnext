package com.canpse.punho;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.content.SharedPreferences;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.text.InputType;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.TextView;

/**
 * Single screen: PC address, key, connect/disconnect.
 * Pairing: the PC panel's QR code opens wristnext://pair?u=ADDRESS&k=KEY, which fills both fields.
 */
public class MainActivity extends Activity {
    static final String PADRAO_URL = BuildToken.URL;  // empty in the public build; set by pairing

    private SharedPreferences prefs;
    private EditText url, token;
    private TextView explica;

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        if (Build.VERSION.SDK_INT >= 33) {
            requestPermissions(new String[]{"android.permission.POST_NOTIFICATIONS"}, 1);
        }
        prefs = getSharedPreferences("punho", MODE_PRIVATE);

        LinearLayout tela = new LinearLayout(this);
        tela.setOrientation(LinearLayout.VERTICAL);
        int m = (int) (24 * getResources().getDisplayMetrics().density);
        tela.setPadding(m, m, m, m);

        explica = new TextView(this);
        tela.addView(explica);

        url = new EditText(this);
        url.setHint("http://PC-IP:8787");
        url.setText(prefs.getString("url", PADRAO_URL));
        url.setInputType(InputType.TYPE_TEXT_VARIATION_URI);
        tela.addView(url);

        token = new EditText(this);
        token.setHint("Key");
        token.setText(prefs.getString("token", BuildToken.TOKEN));
        tela.addView(token);

        Button ligar = new Button(this);
        ligar.setText("Connect");
        ligar.setOnClickListener(v -> conectar());
        tela.addView(ligar);

        Button desligar = new Button(this);
        desligar.setText("Disconnect");
        desligar.setOnClickListener(v -> stopService(new Intent(this, PunhoService.class)));
        tela.addView(desligar);

        setContentView(tela);
        atualizarTexto();
        parear(getIntent());
    }

    @Override
    protected void onNewIntent(Intent intent) {
        super.onNewIntent(intent);
        setIntent(intent);
        parear(intent);
    }

    private void atualizarTexto() {
        boolean pronto = !url.getText().toString().trim().isEmpty();
        explica.setText("WristNext " + PunhoService.VERSAO + "\n" + (pronto
                ? "Tap Connect, then open Music on the watch.\n"
                : "Scan the QR code in the WristNext panel on your PC.\n"));
    }

    /** wristnext://pair?u=http://192.168.1.20:8787&k=KEY: asks before saving, then connects. */
    private void parear(Intent intent) {
        Uri d = intent == null ? null : intent.getData();
        if (d == null || !"wristnext".equals(d.getScheme()) || !"pair".equals(d.getHost())) return;
        final String u = d.getQueryParameter("u"), k = d.getQueryParameter("k");
        if (u == null || k == null || !(u.startsWith("http://") || u.startsWith("https://"))) return;
        new AlertDialog.Builder(this)
                .setTitle("Connect to this PC?")
                .setMessage(u)
                .setPositiveButton("Connect", (dlg, w) -> {
                    url.setText(u);
                    token.setText(k);
                    conectar();
                })
                .setNegativeButton("Cancel", null)
                .show();
    }

    private void conectar() {
        String u = url.getText().toString().trim();
        if (u.isEmpty()) {
            atualizarTexto();
            return;
        }
        prefs.edit()
                .putString("url", u)
                .putString("token", token.getText().toString().trim())
                .apply();
        atualizarTexto();
        Intent i = new Intent(this, PunhoService.class);
        if (Build.VERSION.SDK_INT >= 26) startForegroundService(i); else startService(i);
    }
}
