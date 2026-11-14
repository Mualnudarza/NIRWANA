---
name: feedback_diagram_format
description: Gunakan Mermaid Chart MCP (validate_and_render_mermaid_diagram) untuk visualisasi chat; dilarang diagram ASCII. Mermaid murni untuk dokumen vault.
type: feedback
---

Dilarang menggunakan diagram ASCII untuk representasi visual proses/alur di chat Cowork. Gunakan Mermaid Chart MCP (`mcp__mermaid-chart__validate_and_render_mermaid_diagram` atau artefak interaktif Cowork) secara langsung di chat. Pada berkas dokumen vault, tetap gunakan sintaks Mermaid murni yang dapat dirender oleh Obsidian.

**Why:** Server Mermaid Chart MCP sudah aktif dan tervalidasi merender diagram visual interaktif secara native di chat, menggantikan diagram ASCII teks biasa yang kaku.

**How to apply:** Setiap kali menjelaskan arsitektur, alur proses bisnis, pohon keputusan, atau konsep visual di obrolan chat, panggil tool `mcp__mermaid-chart__validate_and_render_mermaid_diagram` alih-alih mengetik diagram karakter ASCII.
