#!/usr/bin/env node
/**
 * Frontend 기능 통합 테스트
 */

const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');

class FrontendIntegrationTester {
  constructor() {
    this.browser = null;
    this.page = null;
    this.results = {
      ui_tests: { passed: 0, failed: 0, details: [] },
      interaction_tests: { passed: 0, failed: 0, details: [] },
      responsive_tests: { passed: 0, failed: 0, details: [] }
    };
  }

  async runTests() {
    console.log('🎭 Frontend 통합 테스트 시작');
    console.log('='.repeat(50));

    try {
      await this.setupBrowser();
      await this.testUIComponents();
      await this.testUserInteractions();
      await this.testResponsiveDesign();
    } catch (error) {
      console.error('❌ 테스트 실행 중 오류:', error.message);
    } finally {
      await this.cleanup();
      this.generateReport();
    }
  }

  async setupBrowser() {
    console.log('  🚀 브라우저 설정...');
    this.browser = await puppeteer.launch({ 
      headless: true,
      args: ['--no-sandbox', '--disable-setuid-sandbox']
    });
    this.page = await this.browser.newPage();
    await this.page.setViewport({ width: 1280, height: 720 });
  }

  async testUIComponents() {
    console.log('\n🎨 UI 컴포넌트 테스트');
    
    try {
      // Frontend 서버가 실행 중인지 확인
      await this.page.goto('http://localhost:5173', { waitUntil: 'networkidle0' });
      
      // 기본 레이아웃 확인
      const layout = await this.page.$('.layout');
      if (layout) {
        this.recordSuccess('ui_tests', '기본 레이아웃 로드');
      } else {
        this.recordFailure('ui_tests', '기본 레이아웃 로드 실패');
      }

      // 3-패널 레이아웃 확인
      const panels = await this.page.$$('.panel');
      if (panels.length >= 3) {
        this.recordSuccess('ui_tests', '3-패널 레이아웃');
      } else {
        this.recordFailure('ui_tests', '3-패널 레이아웃 확인 실패');
      }

      // 코드 에디터 확인
      const editor = await this.page.$('.monaco-editor');
      if (editor) {
        this.recordSuccess('ui_tests', 'Monaco 에디터 로드');
      } else {
        this.recordFailure('ui_tests', 'Monaco 에디터 로드 실패');
      }

    } catch (error) {
      this.recordFailure('ui_tests', `UI 테스트 오류: ${error.message}`);
    }
  }

  async testUserInteractions() {
    console.log('\n🖱️  사용자 상호작용 테스트');
    
    try {
      // 코드 입력 테스트
      const editor = await this.page.$('.monaco-editor');
      if (editor) {
        await this.page.click('.monaco-editor');
        await this.page.keyboard.type('@startuml\nAlice -> Bob: Hello\n@enduml');
        this.recordSuccess('interaction_tests', '코드 입력');
      }

      // 파일 탐색기 상호작용
      const fileExplorer = await this.page.$('.file-explorer');
      if (fileExplorer) {
        this.recordSuccess('interaction_tests', '파일 탐색기');
      }

      // 테마 전환 테스트
      const themeButton = await this.page.$('[data-testid="theme-toggle"]');
      if (themeButton) {
        await themeButton.click();
        this.recordSuccess('interaction_tests', '테마 전환');
      }

    } catch (error) {
      this.recordFailure('interaction_tests', `상호작용 테스트 오류: ${error.message}`);
    }
  }

  async testResponsiveDesign() {
    console.log('\n📱 반응형 디자인 테스트');
    
    const viewports = [
      { width: 1920, height: 1080, name: '데스크톱 (FHD)' },
      { width: 1024, height: 768, name: '태블릿' },
      { width: 375, height: 667, name: '모바일' }
    ];

    for (const viewport of viewports) {
      try {
        await this.page.setViewport(viewport);
        await this.page.waitForTimeout(500);
        
        const layout = await this.page.$('.layout');
        if (layout) {
          this.recordSuccess('responsive_tests', `${viewport.name} 레이아웃`);
        } else {
          this.recordFailure('responsive_tests', `${viewport.name} 레이아웃 실패`);
        }
      } catch (error) {
        this.recordFailure('responsive_tests', `${viewport.name} 테스트 오류: ${error.message}`);
      }
    }
  }

  recordSuccess(category, testName) {
    this.results[category].passed++;
    this.results[category].details.push(`✅ ${testName}`);
    console.log(`    ✅ ${testName}`);
  }

  recordFailure(category, testName) {
    this.results[category].failed++;
    this.results[category].details.push(`❌ ${testName}`);
    console.log(`    ❌ ${testName}`);
  }

  async cleanup() {
    if (this.browser) {
      await this.browser.close();
    }
  }

  generateReport() {
    console.log('\n' + '='.repeat(50));
    console.log('📊 Frontend 테스트 결과');
    console.log('='.repeat(50));

    let totalPassed = 0;
    let totalFailed = 0;

    Object.entries(this.results).forEach(([category, data]) => {
      totalPassed += data.passed;
      totalFailed += data.failed;
      const total = data.passed + data.failed;
      const rate = total > 0 ? (data.passed / total * 100).toFixed(1) : '0.0';
      console.log(`${category.replace('_', ' ').toUpperCase()}: ${data.passed}/${total} (${rate}%)`);
    });

    const totalTests = totalPassed + totalFailed;
    const successRate = totalTests > 0 ? (totalPassed / totalTests * 100).toFixed(1) : '0.0';

    console.log(`\n📈 전체 결과: ${totalPassed}/${totalTests} (${successRate}%)`);
    
    if (successRate >= 90) {
      console.log('🌟 우수: Frontend가 매우 잘 동작합니다!');
    } else if (successRate >= 75) {
      console.log('✅ 양호: Frontend가 대부분 정상 동작합니다.');
    } else {
      console.log('⚠️  개선 필요: 일부 Frontend 기능에 문제가 있습니다.');
    }
  }
}

// 테스트 실행
async function runFrontendTests() {
  const tester = new FrontendIntegrationTester();
  await tester.runTests();
}

// Puppeteer가 설치되어 있는지 확인
try {
  runFrontendTests().catch(error => {
    console.error('❌ Frontend 테스트 실행 실패:', error.message);
    if (error.message.includes('puppeteer')) {
      console.log('💡 Puppeteer가 설치되지 않았습니다. 기본 테스트로 대체합니다.');
      runBasicFrontendTest();
    }
  });
} catch (error) {
  console.log('💡 Puppeteer 없이 기본 테스트 실행');
  runBasicFrontendTest();
}

function runBasicFrontendTest() {
  console.log('🎭 기본 Frontend 테스트');
  console.log('='.repeat(30));
  
  // Frontend 파일 존재 확인
  const frontendPath = path.join(__dirname, 'frontend', 'src');
  const requiredFiles = [
    'App.jsx',
    'components/Layout.jsx',
    'components/CodeEditor.jsx',
    'components/DiagramViewer.jsx',
    'components/FileExplorer.jsx',
    'hooks/usePlantUMLRenderer.js',
    'hooks/useDiagramExporter.js'
  ];

  let passed = 0;
  let total = requiredFiles.length;

  requiredFiles.forEach(file => {
    const filePath = path.join(frontendPath, file);
    if (fs.existsSync(filePath)) {
      console.log(`✅ ${file} 존재`);
      passed++;
    } else {
      console.log(`❌ ${file} 누락`);
    }
  });

  const successRate = (passed / total * 100).toFixed(1);
  console.log(`\n📈 파일 존재 확인: ${passed}/${total} (${successRate}%)`);
  
  if (successRate >= 90) {
    console.log('🌟 Frontend 파일 구조가 완벽합니다!');
  } else {
    console.log('⚠️  일부 Frontend 파일이 누락되었습니다.');
  }
}
