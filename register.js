'use strict';

// AGENT_MANAGER_REGISTER_PATH entry point -- intentionally a no-op.
//
// VoiceForge is NOT a code plugin in the agent-manager sense (those register task sources).
// It is a standalone local web app (its own Flask server on :7436) that Agent Manager
// embeds as a dashboard tab via the manifest-driven tab mechanism (docs/PLUGIN_API.md in
// agent-manager; see ui/voiceforge-tab.js). This file exists only so the plugin can appear in
// plugins.json with a valid `registerPath`; it registers nothing and has no side effects.
module.exports = {};
