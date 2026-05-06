# Project Learnings - Tool-54 AI Service

## Architectural Decisions
1. **Flask Application Factory**: Using Blueprints and an app factory pattern kept the codebase modular and allowed for easy testing.
2. **Strict JSON Prompts**: Enforcing JSON-only responses required explicit prompt engineering (e.g., "Do not include markdown formatting like ```json") to prevent parsing errors.
3. **Resilience & Fallbacks**: Implementing a fallback system ensures that the application degrades gracefully when external AI providers experience downtime or rate limiting.
4. **Caching Strategy**: Utilizing Redis for caching responses significantly reduces API costs and improves latency for identical queries.

## Future Improvements
- **Authentication**: Implementing JWT-based authentication for the service endpoints.
- **RAG Implementation**: Expanding ChromaDB usage to pull specific compliance guidelines (e.g., ISO 27001, PCI-DSS) into the prompts dynamically.
- **Streaming Responses**: Adding Server-Sent Events (SSE) to stream AI responses back to the client for better perceived performance on long report generations.
