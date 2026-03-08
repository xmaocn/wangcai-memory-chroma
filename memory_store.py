#!/usr/bin/env python3
"""旺财的记忆系统 - 基于 Chroma 向量数据库"""

import os
import chromadb
from chromadb.config import Settings

CHROMA_PATH = "/root/.openclaw/workspace/memory/chroma"

class MemoryStore:
    def __init__(self):
        os.makedirs(CHROMA_PATH, exist_ok=True)
        self.client = chromadb.PersistentClient(path=CHROMA_PATH)
        
        # 短期记忆（每日对话）
        self.short_term = self.client.get_or_create_collection(
            name="short_term",
            metadata={"description": "短期对话记忆"}
        )
        
        # 长期记忆（重要信息）
        self.long_term = self.client.get_or_create_collection(
            name="long_term", 
            metadata={"description": "长期记忆"}
        )
    
    # ========== 短期记忆 ==========
    def add_short(self, text: str, metadata: dict = None):
        doc_id = f"short_{len(self.short_term.get()['ids']) + 1}"
        self.short_term.add(
            documents=[text],
            ids=[doc_id],
            metadatas=[metadata or {"type": "conversation"}]
        )
        return doc_id
    
    def search_short(self, query: str, n: int = 5):
        results = self.short_term.query(query_texts=[query], n_results=n)
        return results
    
    # ========== 长期记忆 ==========
    def add_long(self, text: str, metadata: dict = None):
        doc_id = f"long_{len(self.long_term.get()['ids']) + 1}"
        self.long_term.add(
            documents=[text],
            ids=[doc_id],
            metadatas=[metadata or {"type": "memory"}]
        )
        return doc_id
    
    def search_long(self, query: str, n: int = 5):
        results = self.long_term.query(query_texts=[query], n_results=n)
        return results
    
    def get_all_long(self):
        return self.long_term.get()
    
    # ========== 统一搜索 ==========
    def search(self, query: str, n: int = 5):
        """搜索所有记忆"""
        results = self.long_term.query(query_texts=[query], n_results=n)
        return results
    
    # ========== 统计 ==========
    def count(self):
        return {
            "short_term": self.short_term.count(),
            "long_term": self.long_term.count()
        }

if __name__ == "__main__":
    store = MemoryStore()
    counts = store.count()
    print(f"记忆系统初始化完成:")
    print(f"  短期记忆: {counts['short_term']} 条")
    print(f"  长期记忆: {counts['long_term']} 条")
