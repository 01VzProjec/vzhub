package com.vztechcore.vzhub

import android.graphics.Color
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.core.view.WindowCompat
import com.vztechcore.vzhub.ui.screens.home.HomeScreen
import com.vztechcore.vzhub.ui.theme.VzHubTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        // Edge-to-edge: app usa a tela inteira
        enableEdgeToEdge()
        WindowCompat.setDecorFitsSystemWindows(window, false)
        // StatusBar transparente - fica da mesma cor da tela (preto na WebView, cor da tela nas outras)
        window.statusBarColor = Color.TRANSPARENT
        // NavBar transparente - voltar, home, janelas
        window.navigationBarColor = Color.TRANSPARENT
        // Icones da StatusBar brancos (fundo preto)
        WindowCompat.getInsetsController(window, window.decorView).isAppearanceLightStatusBars = false
        WindowCompat.getInsetsController(window, window.decorView).isAppearanceLightNavigationBars = false

        setContent {
            VzHubTheme {
                HomeScreen()
            }
        }
    }
}
