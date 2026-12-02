package com.vztechcore.vzhub.ui.screens.home.sheets

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import com.vztechcore.vzhub.ui.screens.home.AiTab

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun AllAiSheet(
    allAi: List<AiTab>,
    onSelect: (AiTab) -> Unit,
    onDismiss: () -> Unit
) {
    ModalBottomSheet(onDismissRequest = onDismiss) {
        Column(modifier = Modifier.padding(16.dp).fillMaxWidth()) {
            Text("Todas as IAs", style = MaterialTheme.typography.titleLarge)
            Spacer(modifier = Modifier.height(12.dp))
            allAi.forEach { tab ->
                Button(
                    onClick = { onSelect(tab) },
                    modifier = Modifier.fillMaxWidth().padding(vertical = 4.dp)
                ) { Text(tab.name) }
            }
            Spacer(modifier = Modifier.height(16.dp))
        }
    }
}
