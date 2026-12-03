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
