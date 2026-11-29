---
disable-model-invocation: true
name: "MCP-BUILDER"
description: "Guide for creating high-quality Model Context Protocol (MCP) servers in Python or TypeScript."
---

# MCP Server Development Guide

## Overview

Use this skill when building or editing Model Context Protocol (MCP) servers in Python (FastMCP) or TypeScript/Node.js (MCP SDK).

## Core Principles
1. **Tool Design**: Provide clear tool names, concise docstrings, and strict JSON schemas.
2. **Error Handling**: Return clean, structured error messages without breaking server loops.
3. **Execution Context**: Always test MCP tools with real inputs and verify output schemas.
4. **Transport**: Support stdio for local agent integrations and SSE/HTTP for remote setups.

## Workflow
- Analyze target API / resource requirements.
- Choose Python FastMCP or TypeScript SDK.
- Implement server schema and handler functions.
- Validate with local MCP client testing.
