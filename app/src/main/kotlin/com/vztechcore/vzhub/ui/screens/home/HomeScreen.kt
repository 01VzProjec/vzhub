package com.vztechcore.vzhub.ui.screens.home

import android.webkit.WebView
import android.webkit.WebViewClient
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Menu
import androidx.compose.material.icons.filled.MoreVert
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.lifecycle.viewmodel.compose.viewModel
import coil.compose.AsyncImage
import com.vztechcore.vzhub.ui.screens.home.sheets.AllAiSheet
import com.vztechcore.vzhub.ui.screens.home.sheets.DrawerSheet
import com.vztechcore.vzhub.ui.theme.DarkBackground
import com.vztechcore.vzhub.ui.components.VzHubTopBar\nimport com.vztechcore.vzhub.ui.theme.DarkSecondary
import com.vztechcore.vzhub.ui.theme.DarkSurface

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun HomeScreen(
    viewModel: HomeViewModel = viewModel()
) {
    val state by viewModel.uiState.collectAsState()

    Scaffold(
        containerColor = DarkBackground,
        topBar = {
            TopAppBar(
                colors = TopAppBarDefaults.topAppBarColors(containerColor = Color(0xFF000000)),
                navigationIcon = {
                    IconButton(onClick = { viewModel.openDrawer() }) {
                        Icon(Icons.Default.Menu, contentDescription = "Menu", tint = Color.White)
                    }
                },
                title = {
                    Row(modifier = Modifier.fillMaxWidth()) {
                        state.topTabs.forEach { tab ->
                            val selected = tab.id == state.selectedTabId
                            TextButton(onClick = { viewModel.selectTab(tab) }) {
                                Text(
                                    text = tab.name,
                                    color = if (selected) DarkSecondary else Color(0xFF94A3B8)
                                )
                            }
                        }
                    }
                },
                actions = {
                    IconButton(onClick = { viewModel.openAllAiSheet() }) {
                        Icon(Icons.Default.MoreVert, contentDescription = "Mais IAs", tint = Color.White)
                    }
                }
            )
        },
        bottomBar = {
            // Barra inferior - Verificar / Aplicar / Git - base, funcao vem depois
            Surface(color = DarkSurface) {
                Row(
                    modifier = Modifier.fillMaxWidth().padding(12.dp),
                    horizontalArrangement = Arrangement.spacedBy(8.dp)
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
        Box(
            modifier = Modifier
                .fillMaxSize()
                .background(DarkBackground)
                .padding(padding)
        ) {
            // WebView - abre a IA escolhida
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

            // Exemplo Coil - logo / imagem, ja com Coil importado
            // Quando tiver logo, troca a URL abaixo
            AsyncImage(
                model = "https://via.placeholder.com/1x1",
                contentDescription = null,
                modifier = Modifier.size(1.dp)
            )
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
