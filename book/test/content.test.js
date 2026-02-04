const fs = require('fs');
const path = require('path');

describe('Book Content Structure', () => {
  const docsDirPath = path.join(__dirname, '../docs');
  const introFilePath = path.join(docsDirPath, 'introduction.md');

  test('should have a docs directory', () => {
    expect(fs.existsSync(docsDirPath)).toBe(true);
    expect(fs.statSync(docsDirPath).isDirectory()).toBe(true);
  });

  test('should have an introduction.md file in docs', () => {
    expect(fs.existsSync(introFilePath)).toBe(true);
    expect(fs.statSync(introFilePath).isFile()).toBe(true);
  });
});
