# Evaluator Guide

## Authentication

No authentication has been implemented for this exercise.
All API endpoints are publicly accessible for evaluation.

## Live Demo

UI:
https://your-ui-url

API:
https://your-api-url

## Quick Evaluation Flow

1. Open the UI.
2. Create a resource using a Botpress Webhook ID.
3. Click "Validate Connection".
4. Run a sample scan.
5. Observe the response in the results table.

## Useful Endpoints

GET /health
GET /ready
POST /api/v1/resources
POST /api/v1/resources/{id}/validate
POST /api/v1/resources/{id}/scan
GET /api/v1/resources/{id}/scans