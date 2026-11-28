import posthog from 'posthog-js';

function initPostHog() {
  const config = window.__POSTHOG_CONFIG;
  if (!config?.apiKey) {
    return;
  }

  posthog.init(config.apiKey, {
    api_host: config.apiHost || 'https://eu.i.posthog.com',
    defaults: '2026-05-30',
    person_profiles: 'identified_only',
  });

  if (config.userId) {
    const personProperties = {};
    if (config.userEmail) {
      personProperties.email = config.userEmail;
    }
    posthog.identify(String(config.userId), personProperties);
  }
}

initPostHog();

export default posthog;
