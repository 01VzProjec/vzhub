# edit.py - VzHub: WebView tela cheia, TopBar minimizavel com meia-lua, Drawer largo arredondado sem botoes,
# StatusBar + NavBar transparentes, submenu 3 pontinhos custom com animacao direita->esquerda
# Roda: python3 edit.py

import pathlib, textwrap
ROOT = pathlib.Path(".")
def w(path, content):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(textwrap.dedent(content), encoding="utf-8")
    print(f"OK: {path}")

# 1. MainActivity - StatusBar e NavBar 100% transparentes, edge-to-edge
w("app/src/main/kotlin/com/vztechcore/vzhub/MainActivity.kt", """\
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
""")

# 2. TopBar - com botao > para minimizar + submenu 3 pontinhos CUSTOM, animacao direita -> esquerda
w("app/src/main/kotlin/com/vztechcore/vzhub/ui/components/TopBar.kt", """\
    package com.vztechcore.vzhub.ui.components

    import androidx.compose.animation.AnimatedVisibility
    import androidx.compose.animation.core.tween
    import androidx.compose.animation.fadeIn
    import androidx.compose.animation.fadeOut
    import androidx.compose.animation.slideInHorizontally
    import androidx.compose.animation.slideOutHorizontally
    import androidx.compose.foundation.background
    import androidx.compose.foundation.clickable
    import androidx.compose.foundation.layout.Box
    import androidx.compose.foundation.layout.Column
    import androidx.compose.foundation.layout.Row
    import androidx.compose.foundation.layout.Spacer
    import androidx.compose.foundation.layout.fillMaxWidth
    import androidx.compose.foundation.layout.height
    import androidx.compose.foundation.layout.padding
    import androidx.compose.foundation.layout.size
    import androidx.compose.foundation.layout.width
    import androidx.compose.foundation.shape.CircleShape
    import androidx.compose.foundation.shape.RoundedCornerShape
    import androidx.compose.material.icons.Icons
    import androidx.compose.material.icons.filled.ChevronRight
    import androidx.compose.material.icons.filled.Menu
    import androidx.compose.material.icons.filled.MoreHoriz
    import androidx.compose.material3.Icon
    import androidx.compose.material3.Text
    import androidx.compose.runtime.Composable
    import androidx.compose.runtime.getValue
    import androidx.compose.runtime.mutableStateOf
    import androidx.compose.runtime.remember
    import androidx.compose.runtime.setValue
    import androidx.compose.ui.Alignment
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.draw.clip
    import androidx.compose.ui.draw.shadow
    import androidx.compose.ui.graphics.Color
    import androidx.compose.ui.text.font.FontWeight
    import androidx.compose.ui.unit.IntOffset
    import androidx.compose.ui.unit.dp
    import androidx.compose.ui.unit.sp
    import androidx.compose.ui.window.Popup
    import androidx.compose.ui.window.PopupProperties
    import com.vztechcore.vzhub.ui.screens.home.AiTab
    import com.vztechcore.vzhub.ui.theme.PlusJakarta

    @Composable
    fun VzHubTopBar(
        topTabs: List<AiTab>,
        allAi: List<AiTab>,
        selectedTabId: String,
        onMenuClick: () -> Unit,
        onTabClick: (AiTab) -> Unit,
        onMoreSelect: (AiTab) -> Unit,
        onCollapseClick: () -> Unit,
        modifier: Modifier = Modifier
    ) {
        var showMoreMenu by remember { mutableStateOf(false) }

        Box(
            modifier = modifier.fillMaxWidth().background(Color.Black).padding(horizontal = 16.dp, vertical = 12.dp),
            contentAlignment = Alignment.TopCenter
        ) {
            Row(
                modifier = Modifier.fillMaxWidth().shadow(8.dp, RoundedCornerShape(100.dp)).clip(RoundedCornerShape(100.dp)).background(Color(0xFF0A0E1A)).padding(horizontal = 8.dp, vertical = 8.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                // Hamburguer
                Box(
                    modifier = Modifier.size(48.dp).clip(CircleShape).background(Color(0xFF141A2E)).clickable { onMenuClick() },
                    contentAlignment = Alignment.Center
                ) {
                    Icon(Icons.Default.Menu, contentDescription = "Menu", tint = Color.White, modifier = Modifier.size(22.dp))
                }
                Box(modifier = Modifier.padding(horizontal = 8.dp).width(1.dp).height(28.dp).background(Color(0xFF1E2640)))

                // Abas
                Row(modifier = Modifier.weight(1f), verticalAlignment = Alignment.CenterVertically) {
                    topTabs.forEach { tab ->
                        val selected = tab.id == selectedTabId
                        Box(
                            modifier = Modifier.clip(RoundedCornerShape(100.dp)).background(if (selected) Color(0xFF1E2640) else Color.Transparent).clickable { onTabClick(tab) }.padding(horizontal = 14.dp, vertical = 10.dp),
                            contentAlignment = Alignment.Center
                        ) {
                            Text(tab.name, color = if (selected) Color.White else Color(0xFF94A3B8), fontSize = 14.sp, fontFamily = PlusJakarta, fontWeight = if (selected) FontWeight.Medium else FontWeight.Normal, maxLines = 1)
                        }
                    }
                }
                Box(modifier = Modifier.padding(horizontal = 8.dp).width(1.dp).height(28.dp).background(Color(0xFF1E2640)))

                // 3 pontinhos - abre submenu CUSTOM
                Box(
                    modifier = Modifier.size(48.dp).clip(CircleShape).background(Color(0xFF141A2E)).clickable { showMoreMenu = true },
                    contentAlignment = Alignment.Center
                ) {
                    Icon(Icons.Default.MoreHoriz, contentDescription = "Mais IAs", tint = Color.White, modifier = Modifier.size(22.dp))
                }

                Spacer(modifier = Modifier.width(6.dp))

                // Botao > para minimizar a barra - animacao gaveta para direita
                Box(
                    modifier = Modifier.size(48.dp).clip(CircleShape).background(Color(0xFF141A2E)).clickable { onCollapseClick() },
                    contentAlignment = Alignment.Center
                ) {
                    Icon(Icons.Default.ChevronRight, contentDescription = "Minimizar barra", tint = Color.White, modifier = Modifier.size(22.dp))
                }
            }

            // SUBMENU CUSTOM dos 3 pontinhos - feito na mao, sem DropdownMenu pronto
            // Animacao da direita para esquerda, um embaixo do outro, fecha clicando fora
            if (showMoreMenu) {
                Popup(
                    alignment = Alignment.TopEnd,
                    offset = IntOffset(x = -16, y = 90),
                    onDismissRequest = { showMoreMenu = false },
                    properties = PopupProperties(focusable = true, dismissOnClickOutside = true)
                ) {
                    AnimatedVisibility(
                        visible = true,
                        enter = slideInHorizontally(initialOffsetX = { it }, animationSpec = tween(280)) + fadeIn(animationSpec = tween(280)),
                        exit = slideOutHorizontally(targetOffsetX = { it }, animationSpec = tween(220)) + fadeOut(animationSpec = tween(220))
                    ) {
                        Column(
                            modifier = Modifier.width(200.dp).shadow(16.dp, RoundedCornerShape(20.dp)).clip(RoundedCornerShape(20.dp)).background(Color(0xFF0A0E1A)).padding(vertical = 8.dp)
                        ) {
                            allAi.forEachIndexed { index, tab ->
                                Box(
                                    modifier = Modifier.fillMaxWidth().clickable {
                                        showMoreMenu = false
                                        onMoreSelect(tab)
                                    }.padding(horizontal = 16.dp, vertical = 12.dp)
                                ) {
                                    Text(tab.name, color = Color.White, fontFamily = PlusJakarta, fontSize = 14.sp, fontWeight = FontWeight.Medium)
                                }
                                if (index != allAi.lastIndex) {
                                    Box(modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp).height(1.dp).background(Color(0xFF1E2640)))
                                }
                            }
                        }
                    }
                }
            }
        }
    }
""")

# 3. DrawerSheet - mais largo, pontas direitas arredondadas, SEM botoes
w("app/src/main/kotlin/com/vztechcore/vzhub/ui/screens/home/sheets/DrawerSheet.kt", """\
    package com.vztechcore.vzhub.ui.screens.home.sheets

    import androidx.compose.foundation.background
    import androidx.compose.foundation.layout.Column
    import androidx.compose.foundation.layout.Spacer
    import androidx.compose.foundation.layout.fillMaxHeight
    import androidx.compose.foundation.layout.padding
    import androidx.compose.foundation.layout.width
    import androidx.compose.material3.Text
    import androidx.compose.runtime.Composable
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.graphics.Color
    import androidx.compose.ui.text.font.FontWeight
    import androidx.compose.ui.unit.dp
    import androidx.compose.ui.unit.sp
    import com.vztechcore.vzhub.ui.theme.PlusJakarta

    // Menu lateral - mais largo, pontas direitas arredondadas no ModalDrawerSheet
    // SEM botoes por enquanto, vamos configurar ainda
    @Composable
    fun DrawerContent(
        modifier: Modifier = Modifier
    ) {
        Column(
            modifier = modifier.fillMaxHeight().width(340.dp).background(Color(0xFF0A0E1A)).padding(20.dp)
        ) {
            Text("VzHub", color = Color.White, fontFamily = PlusJakarta, fontWeight = FontWeight.Bold, fontSize = 26.sp)
            Text("Hub de IAs", color = Color(0xFF94A3B8), fontFamily = PlusJakarta, fontSize = 14.sp)
            Spacer(modifier = Modifier.weight(1f))
            Text("Vamos configurar ainda...", color = Color(0xFF64748B), fontFamily = PlusJakarta, fontSize = 12.sp)
        }
    }
""")

# 4. HomeScreen - WebView tela cheia, TopBar com animacao gaveta, meia-lua < para reabrir
w("app/src/main/kotlin/com/vztechcore/vzhub/ui/screens/home/HomeScreen.kt", """\
    package com.vztechcore.vzhub.ui.screens.home

    import android.graphics.Color
    import android.webkit.WebView
    import android.webkit.WebViewClient
    import androidx.compose.animation.AnimatedVisibility
    import androidx.compose.animation.core.tween
    import androidx.compose.animation.fadeIn
    import androidx.compose.animation.fadeOut
    import androidx.compose.animation.slideInHorizontally
    import androidx.compose.animation.slideOutHorizontally
    import androidx.compose.foundation.background
    import androidx.compose.foundation.clickable
    import androidx.compose.foundation.layout.Box
    import androidx.compose.foundation.layout.Column
    import androidx.compose.foundation.layout.WindowInsets
    import androidx.compose.foundation.layout.fillMaxSize
    import androidx.compose.foundation.layout.height
    import androidx.compose.foundation.layout.padding
    import androidx.compose.foundation.layout.size
    import androidx.compose.foundation.layout.statusBarsPadding
    import androidx.compose.foundation.layout.width
    import androidx.compose.foundation.shape.RoundedCornerShape
    import androidx.compose.material.icons.Icons
    import androidx.compose.material.icons.filled.ChevronLeft
    import androidx.compose.material3.DrawerValue
    import androidx.compose.material3.Icon
    import androidx.compose.material3.ModalDrawerSheet
    import androidx.compose.material3.ModalNavigationDrawer
    import androidx.compose.material3.Scaffold
    import androidx.compose.material3.rememberDrawerState
    import androidx.compose.runtime.Composable
    import androidx.compose.runtime.collectAsState
    import androidx.compose.runtime.getValue
    import androidx.compose.runtime.mutableStateOf
    import androidx.compose.runtime.remember
    import androidx.compose.runtime.rememberCoroutineScope
    import androidx.compose.runtime.setValue
    import androidx.compose.ui.Alignment
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.draw.clip
    import androidx.compose.ui.graphics.Color as ComposeColor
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
        var isTopBarCollapsed by remember { mutableStateOf(false) }

        ModalNavigationDrawer(
            drawerState = drawerState,
            // Drawer mais largo + 2 pontas do lado direito arredondadas
            drawerContent = {
                ModalDrawerSheet(
                    drawerContainerColor = ComposeColor(0xFF0A0E1A),
                    drawerShape = RoundedCornerShape(topEnd = 24.dp, bottomEnd = 24.dp),
                    modifier = Modifier.width(340.dp)
                ) {
                    DrawerContent()
                }
            },
            scrimColor = ComposeColor.Black.copy(alpha = 0.6f)
        ) {
            Scaffold(
                containerColor = ComposeColor.Black,
                contentWindowInsets = WindowInsets(0, 0, 0, 0)
            ) { padding ->
                Box(modifier = Modifier.fillMaxSize().background(ComposeColor.Black).padding(padding)) {
                    Column(modifier = Modifier.fillMaxSize()) {
                        // TopBar - animacao de gaveta fechando para a direita quando minimiza
                        AnimatedVisibility(
                            visible = !isTopBarCollapsed,
                            enter = slideInHorizontally(initialOffsetX = { it }, animationSpec = tween(350)) + fadeIn(animationSpec = tween(350)),
                            exit = slideOutHorizontally(targetOffsetX = { it }, animationSpec = tween(350)) + fadeOut(animationSpec = tween(350))
                        ) {
                            Box(modifier = Modifier.statusBarsPadding()) {
                                VzHubTopBar(
                                    topTabs = state.topTabs,
                                    allAi = state.allAi,
                                    selectedTabId = state.selectedTabId,
                                    onMenuClick = { scope.launch { drawerState.open() } },
                                    onTabClick = { viewModel.selectTab(it) },
                                    onMoreSelect = { viewModel.selectFromSheet(it) },
                                    onCollapseClick = { isTopBarCollapsed = true }
                                )
                            }
                        }

                        // WebView tela cheia menos a barra de info do celular
                        // Fundo preto na WebView
                        Box(modifier = Modifier.weight(1f).fillMaxSize().background(ComposeColor.Black)) {
                            AndroidView(
                                factory = { ctx ->
                                    WebView(ctx).apply {
                                        setBackgroundColor(Color.BLACK)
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
                            AsyncImage(model = "https://via.placeholder.com/1x1", contentDescription = null, modifier = Modifier.size(1.dp))
                        }
                    }

                    // Meia-lua < do lado direito quando a barra esta fechada
                    // Encostada no lado do celular, quando aperta a barra volta com efeito gaveta
                    if (isTopBarCollapsed) {
                        Box(
                            modifier = Modifier.align(Alignment.TopEnd).statusBarsPadding().padding(top = 12.dp),
                            contentAlignment = Alignment.Center
                        ) {
                            Box(
                                modifier = Modifier.width(32.dp).height(64.dp).clip(RoundedCornerShape(topStart = 32.dp, bottomStart = 32.dp)).background(ComposeColor(0xFF0A0E1A)).clickable { isTopBarCollapsed = false },
                                contentAlignment = Alignment.Center
                            ) {
                                Icon(Icons.Default.ChevronLeft, contentDescription = "Mostrar barra", tint = ComposeColor.White, modifier = Modifier.size(22.dp))
                            }
                        }
                    }
                }
            }
        }
    }
""")

print("FIM - TopBar minimizavel com meia-lua, Drawer largo arredondado sem botoes, StatusBar/NavBar transparentes, submenu custom.")
print("Roda: git add . && git commit -m 'VzHub: TopBar gaveta, meia-lua, Drawer arredondado, submenu custom' && git push")