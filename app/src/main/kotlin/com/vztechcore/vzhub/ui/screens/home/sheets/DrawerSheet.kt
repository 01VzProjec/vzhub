package com.vztechcore.vzhub.ui.screens.home.sheets

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun DrawerSheet(onDismiss: () -> Unit) {
    ModalDrawerSheet {
        Column(modifier = Modifier.padding(16.dp)) {
            Text("VzHub", style = MaterialTheme.typography.headlineSmall)
            Text("Menu lateral - base, configurar depois", style = MaterialTheme.typography.bodyMedium)
            Spacer(modifier = Modifier.height(16.dp))
            Text("• Inicio")
            Text("• Verificacao")
            Text("• Git - Commits locais")
            Text("• Dublagem (futuro)")
            Text("• Google AI Studio (futuro)")
            Text("• Configuracoes")
            Spacer(modifier = Modifier.height(16.dp))
            Button(onClick = onDismiss, modifier = Modifier.fillMaxWidth()) {
                Text("Fechar")
            }
        }
    }
}
