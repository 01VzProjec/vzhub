package com.vztechcore.vzhub.data

import org.eclipse.jgit.api.Git
import java.io.File

data class LocalCommit(
    val id: String,
    val message: String,
    val timestamp: Long,
    val filesChanged: List<String>
)

// Data: commits locais, recuperar commit passado se der erro
class LocalCommitManager(private val repoDir: File) {
    fun saveLocalCommit(message: String): String {
        val git = Git.open(repoDir)
        git.add().addFilepattern(".").call()
        val commit = git.commit().setMessage(message).call()
        return commit.name
    }

    fun listLocalCommits(): List<LocalCommit> {
        val git = Git.open(repoDir)
        return git.log().call().map {
            LocalCommit(
                id = it.name,
                message = it.shortMessage,
                timestamp = it.commitTime.toLong() * 1000L,
                filesChanged = emptyList()
            )
        }
    }

    fun restoreCommit(id: String): Boolean {
        return try {
            val git = Git.open(repoDir)
            git.reset().setMode(org.eclipse.jgit.api.ResetCommand.ResetType.HARD).setRef(id).call()
            true
        } catch (e: Exception) {
            false
        }
    }
}
