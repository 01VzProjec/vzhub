package com.vztechcore.vzhub.core

// Core: verificacao em 3 modos
// 1 - So arquivos modificados
// 2 - Todo projeto, menos .md, binarios, etc
// 3 - Modulo escolhido
object Verifier {
    val IGNORED_EXTENSIONS = setOf("md", "txt", "png", "jpg", "jpeg", "mp3", "bin", "jar", "aab", "apk")
    val IGNORED_DIRS = setOf(".git", "build", ".gradle", ".idea")

    fun checkBraces(content: String): Boolean {
        val openBrace = content.count { it == '{' }
        val closeBrace = content.count { it == '}' }
        val openParen = content.count { it == '(' }
        val closeParen = content.count { it == ')' }
        return openBrace == closeBrace && openParen == closeParen
    }

    fun isIgnoredFile(fileName: String): Boolean {
        val ext = fileName.substringAfterLast('.', "")
        return ext.lowercase() in IGNORED_EXTENSIONS
    }
}
