# DESIGN

## 1. Problem Statement

Explain:

- Enterprise companies deploy many AI agents.
- AI security platforms need a standard way to connect to different AI providers.
- Connectors abstract platform-specific APIs.
- This connector integrates with Botpress and allows onboarding, validation, and execution of security test prompts.

## 2. Architecture Diagram

+-------------+
|  React UI   |
+-------------+
       |
       | HTTP
       v
+------------------+
| FastAPI Backend  |
+------------------+
       |
       | Python Interface
       v
+------------------+
| BotpressScanner  |
+------------------+
       |
       | HTTP
       v
+------------------+
| Botpress Chat API|
+------------------+
       |
       v
+------------------+
| Botpress Bot     |
+------------------+

## 3. Onboarding Model

- ### FIELDS
    | Field          | Required |
    | -------------- | -------- |
    | account_name   | Yes      |
    | resource_name  | Yes      |
    | webhook_id     | Yes      |
    | encryption_key | Optional |
    | user_id        | Optional |
    | description    | Optional |

- ### Validation Rules
      - Required fields cannot be empty.
      - Webhook ID must be alphanumeric.
      - Duplicate resource names allowed.
      - Validation is performed separately using validate_target().

- ### Secret Storage
      - Secrets never committed to Git.
      - .env.example provided.
      - Environment variables used for deployment.
      - Encryption keys redacted from API responses.

## 4. Botpress Integration Deep Dive

- ### Validation
      - GET /hello
      - Create/connect user.
      - Create conversation.

- ### Scan Execution
      - Create message.
      - Poll listMessages.
      - Extract latest bot text.
      - Return structured result.

## 5. Session / Conversation Strategy
   - One new conversation per scan.
   - Avoids context leakage.
   - Simplifies test isolation.
   - reset_conversation() clears active conversation id.

## 6. Error Handling Matrix
| HTTP Code | User Message          |
| --------- | --------------------- |
| 401       | Authentication failed |
| 403       | Access denied         |
| 404       | Invalid webhook ID    |
| 429       | Rate limit exceeded   |
| 5xx       | Botpress unavailable  |
| Timeout   | Bot did not respond   |

Internal stack traces and secrets are never returned to the UI.

## 7. Security

   - Credential Storage
     - Environment variables.
     - .env excluded from Git.

   - Log Redaction
     - Webhook IDs partially masked.
     - Encryption keys never logged.    

   - SSRF Protection
     - User provides only a webhook ID.
     - Connector constructs the Botpress URL internally.
     - Arbitrary URLs cannot be requested.

   - Rate Limits
     - Connector surfaces 429 errors.
     - Simple retry/backoff can be added later.   

## 8. Observability
### Structured Logs

Example:

 - INFO resource_created id=res_001
 - INFO validation_success id=res_001 latency=125ms
 - INFO scan_completed id=res_001 duration=1830ms
 - WARN botpress_timeout id=res_001

### Production Metrics
   - validation_success_total
   - scan_success_total
   - scan_failure_total
   - average_scan_duration_ms
   - rate_limit_count

## 9. Testing Strategy
   - Unit Tests
     - validate success.
     - validate timeout.
     - validate 404.
     - execute_test success.
     - execute_test timeout.
     - reset conversation.
     - error sanitization.
     - text extraction.

   - Integration Tests
     Mock Botpress server implementing:
     - /hello
     - connect
     - createConversation
     - createMessage
     - listMessages
     - delayed reply
     - 429 rate limit

   - Live Smoke Test
     - Onboard.
     - Validate.
     - Run one scan.
     - Verify UI response.

CI uses only mocked Botpress services.

## 10. Production Hardening

Conceptual improvements:

- Feature flags for SSE.
- API versioning (/api/v1).
- Multi-tenant database separation.
- Connector abstraction for future platforms.
- Retry with exponential backoff.

## 11. Known Limitations
- Polling instead of SSE.
- Only text responses parsed.
- SQLite not intended for production.
- Botpress free tier message limits.
- Single-user open demo deployment.






