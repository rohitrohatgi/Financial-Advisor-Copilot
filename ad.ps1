curl -X POST \ 
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
-H "X-Goog-User-Project: ctrl-ai-disrupt-1-d043" \
"https://discoveryengine.googleapis.com/v1alpha/projects/trl-ai-disrupt-1-d043/locations/global/collections/default_collection/engines/advisor-copilot_1754448974913/assistants/default_assistant/agents" \
-d '{
"displayName": "financial_coordinator",
"description": "DESCRIPTION",
"icon": {
"uri": "ICON_URI"
},
"adk_agent_definition": {
"tool_settings": {
"tool_description": "TOOL_DESCRIPTION"
},
"provisioned_reasoning_engine": {
"reasoning_engine":
"projects/PROJECT_ID/locations/REASONING_ENGINE_LOCATION/reasoningEngines/ADK_DEPLOYMENT_ID"
},
"authorizations": [
"projects/PROJECT_ID/locations/global/authorizations/AUTH_ID"

]
}
}'