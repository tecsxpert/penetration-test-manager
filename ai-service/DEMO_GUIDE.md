# Demo Day Execution Guide - Penetration Test Manager

## Introduction Script
"Welcome to the demo of Tool-54: Penetration Test Manager. Today I will showcase the AI-powered backend service that automates the generation of vulnerability descriptions, mitigation recommendations, and executive reports using the Groq API."

## Endpoint 1: `/describe`
- **Action**: Show a raw, messy vulnerability input (e.g., "found sqli in login bypass auth").
- **Expected Outcome**: The AI returns a perfectly structured JSON with a professional title, detailed description, impact analysis, and severity rating.
- **Talking Point**: "Notice how the system standardizes unstructured inputs into a consistent, report-ready format."

## Endpoint 2: `/recommend`
- **Action**: Pass the generated description to the `/recommend` endpoint.
- **Expected Outcome**: Returns exactly 3 distinct mitigation strategies categorized by action type and priority.
- **Talking Point**: "This saves penetration testers hours of manual research by providing immediate, actionable fixes."

## Endpoint 3: `/generate-report`
- **Action**: Pass an array of multiple vulnerabilities.
- **Expected Outcome**: An executive summary detailing the security posture and key items to address.
- **Talking Point**: "The system synthesizes multiple findings into a cohesive narrative suitable for stakeholders."

## Highlighting Resilience (Fallback System)
- **Action**: Briefly mention what happens if the upstream AI fails (e.g., timeout).
- **Talking Point**: "We've built in a robust fallback mechanism that returns safe, mock data to ensure the UI never breaks, complete with a flag indicating the fallback state."

## Highlighting Performance (Caching)
- **Action**: Hit the same endpoint twice in rapid succession.
- **Talking Point**: "Through Redis caching with SHA-256 key generation, repeated requests are served instantly, bypassing the AI processing delay entirely."
