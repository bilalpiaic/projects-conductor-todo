const fs = require('fs');
const path = require('path');

describe('GitHub Pages Deployment Configuration', () => {
  const configPath = path.join(__dirname, '../docusaurus.config.js');
  let configContent;

  beforeAll(() => {
    configContent = fs.readFileSync(configPath, 'utf8');
  });

  test('should contain the correct baseUrl for GitHub Pages', () => {
    expect(configContent).toContain("baseUrl: '/ai-spec-driven-unified-book-project/',");
  });

  test('should contain the correct projectName for GitHub Pages', () => {
    expect(configContent).toContain("projectName: 'ai-spec-driven-unified-book-project',");
  });

  test('should contain the correct organizationName', () => {
    // Assuming 'facebook' as a placeholder in the initial Docusaurus config
    // In a real scenario, this would be the user's GitHub username or organization
    expect(configContent).toContain("organizationName: '<your-github-username>',");
  });
});
