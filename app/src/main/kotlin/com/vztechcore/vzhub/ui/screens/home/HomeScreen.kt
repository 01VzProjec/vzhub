package com.vztechcore.vzhub.ui.screens.home

import android.webkit.WebView
import android.webkit.WebViewClient
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.material3.DrawerValue
import androidx.compose.material3.ModalNavigationDrawer
import androidx.compose.material3.Scaffold
import androidx.compose.material3.rememberDrawerState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.lifecycle.viewmodel.compose.viewModel
import coil.compose.AsyncImage
import com.vztechcore.vzhub.ui.components.VzHubTopBar
import com.vztechcore.vzhub.ui.screens.home.sheets.DrawerContent
import com.vztechcore.vzhub.ui.theme.DarkBackground
import kotlinx.coroutines.launch

@Composable
fun HomeScreen(
    viewModel: HomeViewModel = viewModel()
) {
    val state by viewModel.uiState.collectAsState()
    val drawerState = rememberDrawerState(initialValue = DrawerValue.Closed)
    val scope = rememberCoroutineScope()

    // Drawer bonito: animacao suave esquerda -> direita, fecha clicando fora (scrim)
    ModalNavigationDrawer(
        drawerState = drawerState,
        drawerContent = {
            DrawerContent(onDismiss = { scope.launch { drawerState.close() } })
        },
        scrimColor = Color(0xFF000000).copy(alpha = 0.6f)
    ) {
        Scaffold(
            containerColor = DarkBackground
            // SEM bottomBar - tu pediu para tirar a barra inferior
        ) { padding ->
            Column(
                modifier = Modifier.fillMaxSize().background(DarkBackground).padding(padding)
            ) {
                VzHubTopBar(
                    topTabs = state.topTabs,
                    allAi = state.allAi,
                    selectedTabId = state.selectedTabId,
                    onMenuClick = { scope.launch { drawerState.open() } },
                    onTabClick = { viewModel.selectTab(it) },
                    onMoreSelect = { viewModel.selectFromSheet(it) }
                )

                Box(modifier = Modifier.fillMaxSize().background(DarkBackground)) {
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
        }
    }
}
