---
name: feedback_diagram_format
description: Use Goodnotes MCP (generate_mermaid_diagram/draw_svg_image) for chat visualizations; do not use ASCII diagrams. Mermaid remains canonical for vault documents.
type: feedback
---

Dilarang menggunakan diagram ASCII untuk representasi visual proses/alur di chat Cowork. Gunakan Goodnotes MCP (`mcp__goodnotes__generate_mermaid_diagram` untuk flowchart, mindmap, timeline; `mcp__goodnotes__draw_svg_image` untuk visual teknis/vektor kustom; atau artefak interaktif Cowork) secara langsung di chat. Pada berkas dokumen vault, tetap gunakan sintaks Mermaid murni yang dapat dirender oleh Obsidian.

**Why:** Server MCP Goodnotes dan integrasi artefak Cowork sudah aktif dan berjalan stabil, sehingga visualisasi interaktif rendered resmi menggantikan diagram ASCII teks biasa yang kaku.

**How to apply:** Setiap kali menjelaskan arsitektur, alur proses bisnis, pohon keputusan, atau konsep visual di obrolan chat, panggil tool `mcp__goodnotes__generate_mermaid_diagram` atau `mcp__goodnotes__draw_svg_image` alih-alih mengetik diagram karakter ASCII.
