const fs = require('fs');
const path = require('path');

describe('Docusaurus Configuration', () => {
  const configPath = path.join(__dirname, '../docusaurus.config.js');
  let configContent;

  beforeAll(() => {
    configContent = fs.readFileSync(configPath, 'utf8');
  });

  test('should contain the correct title', () => {
    expect(configContent).toContain("title: 'AI/Spec-Driven Unified Book'");
  });

  test('should contain the correct tagline', () => {
    expect(configContent).toContain("tagline: 'Intelligent, Personalized, and Interactive Digital Book'");
  });
});
