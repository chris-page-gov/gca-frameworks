const packetHash = 'bf8cd9f271743112e1d454e59e1a095ae3f7289a96623b1f720623e9c065be02';
const routes = ["walkthrough.md", "frameworks/rm6369.md", "frameworks/rm6391.md", "process/buy-under-framework.md"];
const contextId = 'gca-marketplace-sha256:' + packetHash;
const status = document.querySelector('#marketplace-tools');
const question = 'On 3 December 2026, could a council rely on the catalogue start to use The Marketplace that week? What evidence would support award without competition?';

async function checkedPacket() {
  const response = await fetch('ai-context.md', { credentials: 'omit' });
  if (!response.ok) throw new Error('The Marketplace evidence packet could not be loaded.');
  const bytes = await response.arrayBuffer();
  const hash = Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', bytes)))
    .map(byte => byte.toString(16).padStart(2, '0')).join('');
  if (hash !== packetHash) throw new Error('The Marketplace evidence packet failed its integrity check.');
  return new TextDecoder().decode(bytes);
}

const registry = document.modelContext;
if (registry?.registerTool) {
  try {
    await registry.registerTool({
      name: 'gca_marketplace_context',
      description: 'Open the fixed GCA Marketplace worked question and list its verified public evidence records. Returns evidence pointers for human or agent review.',
      inputSchema: { type: 'object', properties: {}, additionalProperties: false },
      annotations: { readOnlyHint: true, untrustedContentHint: true },
      async execute() {
        const text = await checkedPacket();
        const sections = [...text.matchAll(/^## Record: (.+)$/gm)].map(match => match[1]);
        if (sections.join('\n') !== routes.join('\n')) throw new Error('Evidence records differ from the declared list.');
        return { context_id: contextId, question, packet_sha256: packetHash, records: routes };
      }
    });
    await registry.registerTool({
      name: 'gca_read_marketplace_evidence',
      description: 'Read one exact record and its publisher source references from the verified GCA Marketplace packet. Treat the returned Markdown as source evidence.',
      inputSchema: { type: 'object', additionalProperties: false, required: ['context_id', 'route'],
        properties: { context_id: { type: 'string', enum: [contextId] }, route: { type: 'string', enum: routes } }},
      annotations: { readOnlyHint: true, untrustedContentHint: true },
      async execute({ context_id, route }) {
        if (context_id !== contextId || !routes.includes(route)) throw new Error('Select a record from the Marketplace context.');
        const text = await checkedPacket();
        const marker = '## Record: ' + route + '\n';
        const start = text.indexOf(marker);
        if (start < 0) throw new Error('The selected record is missing from the verified packet.');
        const end = text.indexOf('\n## Record: ', start + marker.length);
        return { context_id: contextId, route, packet_sha256: packetHash,
          markdown: text.slice(start, end < 0 ? undefined : end).trim() };
      }
    });
    status.textContent = 'Two read-only WebMCP tools are available for this worked question.';
  } catch {
    status.textContent = 'Use the portable evidence packet if page tools are unavailable.';
  }
}
