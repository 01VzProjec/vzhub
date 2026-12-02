package com.vztechcore.vzhub.ui.components

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Menu
import androidx.compose.material.icons.filled.MoreHoriz
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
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
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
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
    modifier: Modifier = Modifier
) {
    var showMoreMenu by remember { mutableStateOf(false) }

    Box(
        modifier = modifier
            .fillMaxWidth()
            .background(Color(0xFF000000))
            .padding(horizontal = 16.dp, vertical = 12.dp),
        contentAlignment = Alignment.TopCenter
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .shadow(8.dp, RoundedCornerShape(100.dp))
                .clip(RoundedCornerShape(100.dp))
                .background(Color(0xFF0A0E1A))
                .padding(horizontal = 8.dp, vertical = 8.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
            // Hamburguer em circulo
            Box(
                modifier = Modifier.size(48.dp).clip(CircleShape).background(Color(0xFF141A2E)).clickable { onMenuClick() },
                contentAlignment = Alignment.Center
            ) {
                Icon(Icons.Default.Menu, contentDescription = "Menu", tint = Color.White, modifier = Modifier.size(22.dp))
            }

            Box(modifier = Modifier.padding(horizontal = 8.dp).width(1.dp).height(28.dp).background(Color(0xFF1E2640)))

            // Abas - Meta AI | DeepSeek | Gemini
            Row(modifier = Modifier.weight(1f), verticalAlignment = Alignment.CenterVertically) {
                topTabs.forEach { tab ->
                    val selected = tab.id == selectedTabId
                    Box(
                        modifier = Modifier.clip(RoundedCornerShape(100.dp)).background(if (selected) Color(0xFF1E2640) else Color.Transparent).clickable { onTabClick(tab) }.padding(horizontal = 14.dp, vertical = 10.dp),
                        contentAlignment = Alignment.Center
                    ) {
                        Text(
                            text = tab.name,
                            color = if (selected) Color.White else Color(0xFF94A3B8),
                            fontSize = 14.sp,
                            fontFamily = PlusJakarta,
                            fontWeight = if (selected) FontWeight.Medium else FontWeight.Normal,
                            maxLines = 1
                        )
                    }
                }
            }

            Box(modifier = Modifier.padding(horizontal = 8.dp).width(1.dp).height(28.dp).background(Color(0xFF1E2640)))

            // 3 pontinhos - abre submenu flutuante abaixo do icone
            Box {
                Box(
                    modifier = Modifier.size(48.dp).clip(CircleShape).background(Color(0xFF141A2E)).clickable { showMoreMenu = true },
                    contentAlignment = Alignment.Center
                ) {
                    Icon(Icons.Default.MoreHoriz, contentDescription = "Mais IAs", tint = Color.White, modifier = Modifier.size(22.dp))
                }

                // Submenu flutuante - um embaixo do outro, pequeno, fecha se clicar fora
                DropdownMenu(
                    expanded = showMoreMenu,
                    onDismissRequest = { showMoreMenu = false },
                    modifier = Modifier.background(Color(0xFF0A0E1A))
                ) {
                    allAi.forEach { tab ->
                        DropdownMenuItem(
                            text = {
                                Text(tab.name, color = Color.White, fontFamily = PlusJakarta, fontSize = 14.sp)
                            },
                            onClick = {
                                showMoreMenu = false
                                onMoreSelect(tab)
                            }
                        )
                    }
                }
            }
        }
    }
}
