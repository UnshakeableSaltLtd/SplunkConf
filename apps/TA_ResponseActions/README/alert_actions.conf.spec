[notable_to_perplexity_json]
# Parameters for the direct Perplexity API adaptive response action. Every
# param.* key set in default/alert_actions.conf must be declared here, otherwise
# splunkd reports "Invalid key in stanza" for it during its start-up conf check.

param._cam = <string>
* JSON object describing this action's Common Action Model (CAM) classification:
  category, task, subject, technology, supports_adhoc and drilldown_uri.
* drilldown_uri points the action's row in the notable's Adaptive Responses panel
  at the custom KV store-backed notable_agentic_enrichment_drilldown dashboard.
* supports_adhoc must be true for the action to appear under Incident Review's
  "Run Adaptive Response Action".

param.additional_fields = <string>
* JSON object merged into the outgoing payload under "additional_fields".
* Supports $result.<field>$ and $job.<field>$ tokens, substituted per event before
  the JSON is parsed.
* The default ships a "perplexity_ask" block of standing triage checks.

param.field_denylist = <string>
* Comma-separated list of field names removed from the notable before processing.

param.include_raw_event = <boolean>
* Whether to include the _raw event text in the payload.
* Default: 0

param.pretty_print = <boolean>
* Whether to indent the JSON payload for readability.
* Default: 1

param.max_events = <integer>
* Maximum number of result rows processed per invocation.
* Default: 5

param.write_back_comment = <boolean>
* Whether to write the perplexity_ask/perplexity_response pair back to the
  triggering notable as a comment, matched by event_id.
* Default: 1

param.write_back_kvstore = <boolean>
* Whether to persist a structured record of the run to the
  notable_agentic_enrichment KV store collection, keyed by sid and rid.
* Default: 1

param.urgency_override_enabled = <boolean>
* Whether to apply the Splunk-side urgency rules (overnight window, concern
  urgency and hard escalation) to the triggering notable.
* Set to 0 to leave the notable's urgency unchanged.
* Default: 1

param.overnight_start = <string>
* Start of the overnight window, as HH:MM in UTC, during which the notable's
  urgency is set to "high".
* Only start earlier than end is supported; windows that wrap past midnight are not.
* Default: 00:30

param.overnight_end = <string>
* End of the overnight window, as HH:MM in UTC.
* Default: 06:00

param.concern_urgency = informational|low|medium|high|critical
* Urgency set when the validated Perplexity response returns concern=true and the
  notable is outside the overnight window.
* Default: high

param.perplexity_enabled = <boolean>
* Whether to answer the "perplexity_ask" block synchronously via the Perplexity
  API and merge the result in as additional_fields.perplexity_response.
* Default: 1

param.perplexity_api_key_realm = <string>
* storage/passwords realm holding the encrypted Perplexity API key.
* Recommended over the plaintext fallback.

param.perplexity_api_key = <string>
* Plaintext fallback for the Perplexity API key.
* Leave blank when perplexity_api_key_realm is used.

param.perplexity_model = <string>
* Exact Perplexity Agent API "provider/model" id to pin.
* Takes precedence over perplexity_preset when set.
* Default: (blank, which uses perplexity_preset)

param.perplexity_preset = <string>
* Perplexity Agent API managed preset, for example fast-search or pro-search.
* Ignored when perplexity_model is set.
* Default: fast-search

param.github_check_enabled = <boolean>
* Whether to run the deterministic GitHub repository existence check
  (GET https://api.github.com/repos/{owner}/{repo}) before the Perplexity call.
* A 404 is treated as a confirmed non-existent repository and triggers hard
  escalation. A 401 or 403 is reported as a credential failure instead.
* Default: 1

param.github_repo_field = <string>
* Notable field holding the repository to check, as "owner/repo".
* Default: repo

param.github_token_realm = <string>
* storage/passwords realm holding the encrypted GitHub token, set from the command
  line as described in README.md.
* A read-only fine-grained token with Metadata: Read-only permission is sufficient.

param.github_token = <string>
* Plaintext fallback for the GitHub token.
* Leave blank when github_token_realm is used.

param.abuseipdb_check_enabled = <boolean>
* Whether to run the deterministic AbuseIPDB reputation check
  (GET https://api.abuseipdb.com/api/v2/check) for the notable's source IP.
* Default: 1

param.source_ip_field = <string>
* Notable field holding the source IP address to check.
* Default: src

param.abuseipdb_api_key_realm = <string>
* storage/passwords realm holding the encrypted AbuseIPDB API key, set from the
  command line as described in README.md.

param.abuseipdb_api_key = <string>
* Plaintext fallback for the AbuseIPDB API key.
* Leave blank when abuseipdb_api_key_realm is used.

param.abuseipdb_escalation_threshold = <integer>
* AbuseIPDB confidence score (0-100) at or above which the source IP is treated
  as a hard-escalation signal.
* Default: 50

param.hard_escalation_urgency = informational|low|medium|high|critical
* Urgency forced onto the notable when either deterministic check fires. Takes
  precedence over the overnight and concern rules.
* Still gated by param.urgency_override_enabled.
* Default: critical

param.test_connectivity = <boolean>
* Side-effect-free credential check. When set to 1, the action skips all normal
  processing, writes nothing back and only probes the Perplexity credential.
* The outcome is logged as PERPLEXITY AUTH OK, AUTH FAILURE or AUTH SKIPPED in
  notable_to_perplexity_json.log.
* For ad hoc use only, run via sendalert, for example:
* | makeresults | sendalert notable_to_perplexity_json param.test_connectivity=1
* Default: 0

[notable_to_slack_json]
param._cam = <string> JSON object describing this action's Common Action Model (CAM) classification -
  see [notable_to_perplexity_json] above; both actions drill into the SAME dashboard.

param.delivery_method = <string> "file_upload" or "webhook". file_upload sends the complete JSON with
  no size cap via a Slack bot token; webhook is quicker to set up but truncates large payloads.
  Default: file_upload

param.slack_webhook_url = <string> Slack Incoming Webhook URL. Only used when delivery_method=webhook.

param.slack_bot_token_realm = <string> Name of the credential realm in Splunk's storage/passwords
  vault that holds the Slack bot token (xoxb-...). Recommended over storing the token in plaintext.
  Can also be submitted via the app's Setup page in Splunk Web.

param.slack_bot_token = <string> Plaintext fallback for the Slack bot token. Leave blank if using
  slack_bot_token_realm. Only used when delivery_method=file_upload.

param.slack_channel = <string> Slack channel ID (e.g. C0123ABCD) to post/upload the notable JSON to.
  Only used when delivery_method=file_upload. Default: C0BKA6D4AFL (#es-findings).

param.additional_fields = <string> JSON object of extra fields to merge into the outgoing payload
  under "additional_fields" - the SAME template [notable_to_perplexity_json] uses. Any
  "perplexity_ask" block here is posted to Slack unanswered (this action never calls Perplexity).
  Supports $result.<field>$ and $job.<field>$ tokens, which are substituted per-event before the
  JSON is parsed.

param.field_denylist = <string> Comma-separated list of field names to remove from the notable
  before it is sent to Slack.

param.include_raw_event = <bool> Whether to include the _raw event text in the payload. Default: 0

param.pretty_print = <bool> Whether to indent the JSON for readability. Default: 1

param.max_events = <number> Maximum number of result rows to send per invocation. Default: 5

param.write_back_comment = <bool> Whether to POST a comment back to the triggering notable
  (via /services/notable_update, matched by event_id) after a successful Slack send, so the
  collected data appears in that notable's own Activity timeline in Incident Review. Requires
  the action to be invoked in a notable context (event_id present in the result row). Default: 1

param.write_back_kvstore = <bool> Whether to persist a structured record (event_id, delivery
  details, additional_fields JSON, status/error) to the notable_agentic_enrichment KV store
  collection - the SAME collection [notable_to_perplexity_json] writes to - keyed by this
  invocation's sid/rid. Surfaced to analysts via the drilldown_uri configured in param._cam - use
  this when you need real structured fields next to the notable, not just comment text. Default: 1

param.test_connectivity = <bool> Side-effect-free credential check mode. When enabled (1),
  the action skips ALL normal processing (no result rows are read, nothing is sent to Slack,
  nothing is written back to any notable comment or KV store record) and instead resolves +
  probes the Slack credential via auth.test (no message posted). Outcome is logged unambiguously
  as SLACK AUTH OK, AUTH FAILURE, or AUTH SKIPPED in notable_to_slack_json.log. Intended for
  ad-hoc manual invocation via Splunk's sendalert search command, not for use on a real
  correlation search. Default: 0
