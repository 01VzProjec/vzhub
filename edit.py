# edit.py - CORRECAO: reescreve HomeScreen.kt limpo, com VzHubTopBar preta
# Roda: python3 edit.py

import pathlib, textwrap
ROOT = pathlib.Path(".")
def w(path, content):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(textwrap.dedent(content), encoding="utf-8")
    print(f"OK: {path}")

w("app/src/main/kotlin/com/vztechcore/vzhub/ui/screens/home/HomeScreen.kt", """\
    package com.vztechcore.vzhub.ui.screens.home

    import android.webkit.WebView
    import android.webkit.WebViewClient
    import androidx.compose.foundation.background
    import androidx.compose.foundation.layout.Box
    import androidx.compose.foundation.layout.Column
    import androidx.compose.foundation.layout.Row
    import androidx.compose.foundation.layout.Spacer
    import androidx.compose.foundation.layout.fillMaxSize
    import androidx.compose.foundation.layout.fillMaxWidth
    import androidx.compose.foundation.layout.height
    import androidx.compose.foundation.layout.padding
    import androidx.compose.foundation.layout.size
    import androidx.compose.material3.Button
    import androidx.compose.material3.ButtonDefaults
    import androidx.compose.material3.Scaffold
    import androidx.compose.material3.Surface
    import androidx.compose.material3.Text
    import androidx.compose.runtime.Composable
    import androidx.compose.runtime.collectAsState
    import androidx.compose.runtime.getValue
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.graphics.Color
    import androidx.compose.ui.unit.dp
    import androidx.compose.ui.viewinterop.AndroidView
    import androidx.lifecycle.viewmodel.compose.viewModel
    import coil.compose.AsyncImage
    import com.vztechcore.vzhub.ui.components.VzHubTopBar
    import com.vztechcore.vzhub.ui.screens.home.sheets.AllAiSheet
    import com.vztechcore.vzhub.ui.screens.home.sheets.DrawerSheet
    import com.vztechcore.vzhub.ui.theme.DarkBackground
    import com.vztechcore.vzhub.ui.theme.DarkSurface

    @Composable
    fun HomeScreen(
        viewModel: HomeViewModel = viewModel()
    ) {
        val state by viewModel.uiState.collectAsState()

        Scaffold(
            containerColor = DarkBackground,
            bottomBar = {
                Surface(color = DarkSurface) {
                    Row(
                        modifier = Modifier.fillMaxWidth().padding(12.dp),
                        horizontalArrangement = androidx.compose.foundation.layout.Arrangement.spacedBy(8.dp)
                    ) {
                        Button(
                            onClick = { },
                            modifier = Modifier.weight(1f),
                            colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF1E40AF))
                        ) { Text("Verificar") }
                        Button(
                            onClick = { },
                            modifier = Modifier.weight(1f),
                            colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF38BDF8))
                        ) { Text("Aplicar", color = Color.Black) }
                        Button(
                            onClick = { },
                            modifier = Modifier.weight(1f),
                            colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF141A2E))
                        ) { Text("Git") }
                    }
                }
            }
        ) { padding ->
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .background(DarkBackground)
                    .padding(padding)
            ) {
                // TopBar igual a foto, versao preta - pilula flutuante
                VzHubTopBar(
                    topTabs = state.topTabs,
                    selectedTabId = state.selectedTabId,
                    onMenuClick = { viewModel.openDrawer() },
                    onTabClick = { viewModel.selectTab(it) },
                    onMoreClick = { viewModel.openAllAiSheet() }
                )

                Spacer(modifier = Modifier.height(4.dp))

                Box(
                    modifier = Modifier.fillMaxSize().background(DarkBackground)
                ) {
                    AndroidView(
                        factory = { ctx ->
                            WebView(ctx).apply {
                                settings.javaScriptEnabled = true
                                settings.domStorageEnabled = true
                                settings.databaseEnabled = true
                                webViewClient = WebViewClient()
                                loadUrl(state.currentUrl)
                            }
                        },
                        update = { it.loadUrl(state.currentUrl) },
                        modifier = Modifier.fillMaxSize()
                    )

                    AsyncImage(
                        model = "https://via.placeholder.com/1x1",
                        contentDescription = null,
                        modifier = Modifier.size(1.dp)
                    )
                }
            }

            if (state.showAllAiSheet) {
                AllAiSheet(
                    allAi = state.allAi,
                    onSelect = { viewModel.selectFromSheet(it) },
                    onDismiss = { viewModel.closeAllAiSheet() }
                )
            }

            if (state.isDrawerOpen) {
                DrawerSheet(onDismiss = { viewModel.closeDrawer() })
            }
        }
    }
""")

print("FIM - HomeScreen.kt reescrito limpo, com VzHubTopBar preta igual a foto.")
print("Roda: git add . && git commit -m 'fix HomeScreen TopBar' && git push")