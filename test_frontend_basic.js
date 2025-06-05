#!/usr/bin/env node
/**
 * 기본 Frontend 파일 구조 및 통합 테스트
 */

const fs = require('fs');
const path = require('path');

function runBasicFrontendTest() {
  console.log('🎭 Frontend 파일 구조 및 기능 테스트');
  console.log('='.repeat(50));
  
  const frontendPath = path.join(__dirname, 'frontend', 'src');
  
  // 필수 파일 목록
  const requiredFiles = [
    'App.jsx',
    'main.jsx',
    'components/Layout.jsx',
    'components/CodeEditor.jsx',
    'components/DiagramViewer.jsx',
    'components/FileExplorer.jsx',
    'components/ErrorPanel.jsx',
    'components/EnhancedErrorPanel.jsx',
    'components/ExportDialog.jsx',
    'components/EnhancedExportDialog.jsx',
    'hooks/usePlantUMLRenderer.js',
    'hooks/useDiagramExporter.js',
    'hooks/useEnhancedDiagramExporter.js',
    'hooks/usePlantUMLValidator.js',
    'hooks/useEnhancedPlantUMLValidator.js',
    'hooks/useFileManager.js',
    'hooks/useTheme.js',
    'services/api.js',
    'services/apiClient.js',
    'utils/common.js',
    'utils/plantUMLUtils.js'
  ];

  console.log('\n📁 필수 파일 존재 확인:');
  let filesPassed = 0;
  let filesTotal = requiredFiles.length;

  requiredFiles.forEach(file => {
    const filePath = path.join(frontendPath, file);
    if (fs.existsSync(filePath)) {
      console.log(`  ✅ ${file}`);
      filesPassed++;
    } else {
      console.log(`  ❌ ${file} 누락`);
    }
  });

  // CSS 파일 확인
  console.log('\n🎨 CSS 파일 확인:');
  const cssFiles = [
    'index.css',
    'App.css',
    'components/Layout.css',
    'components/CodeEditor.css',
    'components/DiagramViewer.css',
    'components/FileExplorer.css',
    'components/ErrorPanel.css',
    'components/EnhancedErrorPanel.css',
    'components/ExportDialog.css',
    'components/EnhancedExportDialog.css'
  ];

  let cssPassed = 0;
  let cssTotal = cssFiles.length;

  cssFiles.forEach(file => {
    const filePath = path.join(frontendPath, file);
    if (fs.existsSync(filePath)) {
      console.log(`  ✅ ${file}`);
      cssPassed++;
    } else {
      console.log(`  ❌ ${file} 누락`);
    }
  });

  // 패키지 설정 확인
  console.log('\n📦 패키지 설정 확인:');
  const packageJsonPath = path.join(__dirname, 'frontend', 'package.json');
  let packagePassed = 0;
  let packageTotal = 1;

  if (fs.existsSync(packageJsonPath)) {
    try {
      const packageData = JSON.parse(fs.readFileSync(packageJsonPath, 'utf8'));
      console.log(`  ✅ package.json 존재`);
      
      // 주요 의존성 확인
      const requiredDeps = ['react', 'react-dom', 'vite', 'lucide-react'];
      const dependencies = { ...packageData.dependencies, ...packageData.devDependencies };
      
      requiredDeps.forEach(dep => {
        if (dependencies[dep]) {
          console.log(`  ✅ ${dep} 의존성`);
        } else {
          console.log(`  ❌ ${dep} 의존성 누락`);
        }
      });
      
      packagePassed = 1;
    } catch (error) {
      console.log(`  ❌ package.json 파싱 오류: ${error.message}`);
    }
  } else {
    console.log(`  ❌ package.json 누락`);
  }

  // 설정 파일 확인
  console.log('\n⚙️  설정 파일 확인:');
  const configFiles = [
    'frontend/vite.config.js',
    'frontend/index.html',
    'frontend/eslint.config.js'
  ];

  let configPassed = 0;
  let configTotal = configFiles.length;

  configFiles.forEach(file => {
    const filePath = path.join(__dirname, file);
    if (fs.existsSync(filePath)) {
      console.log(`  ✅ ${file}`);
      configPassed++;
    } else {
      console.log(`  ❌ ${file} 누락`);
    }
  });

  // Backend 연동 파일 확인
  console.log('\n🔗 Backend 연동 확인:');
  const apiPath = path.join(frontendPath, 'services', 'api.js');
  let apiPassed = 0;
  let apiTotal = 1;

  if (fs.existsSync(apiPath)) {
    try {
      const apiContent = fs.readFileSync(apiPath, 'utf8');
      const hasPlantUMLAPI = apiContent.includes('plantuml') || apiContent.includes('PlantUML');
      const hasExportAPI = apiContent.includes('export');
      const hasValidateAPI = apiContent.includes('validate');
      
      if (hasPlantUMLAPI && hasExportAPI && hasValidateAPI) {
        console.log(`  ✅ API 클라이언트 완전 구현`);
        apiPassed = 1;
      } else {
        console.log(`  ⚠️  API 클라이언트 일부 누락`);
        apiPassed = 0.5;
      }
    } catch (error) {
      console.log(`  ❌ API 파일 읽기 오류: ${error.message}`);
    }
  } else {
    console.log(`  ❌ API 클라이언트 파일 누락`);
  }

  // 테스트 파일 확인
  console.log('\n🧪 테스트 파일 확인:');
  const testDir = path.join(frontendPath, 'test');
  let testPassed = 0;
  let testTotal = 1;

  if (fs.existsSync(testDir)) {
    const testFiles = fs.readdirSync(testDir).filter(file => file.endsWith('.js') || file.endsWith('.jsx'));
    console.log(`  ✅ 테스트 디렉토리 존재 (${testFiles.length}개 파일)`);
    testPassed = 1;
  } else {
    console.log(`  ❌ 테스트 디렉토리 누락`);
  }

  // 전체 결과 계산
  console.log('\n' + '='.repeat(50));
  console.log('📊 Frontend 테스트 최종 결과');
  console.log('='.repeat(50));

  const totalPassed = filesPassed + cssPassed + packagePassed + configPassed + apiPassed + testPassed;
  const totalTests = filesTotal + cssTotal + packageTotal + configTotal + apiTotal + testTotal;
  const successRate = (totalPassed / totalTests * 100).toFixed(1);

  console.log(`\n📈 카테고리별 결과:`);
  console.log(`  필수 파일: ${filesPassed}/${filesTotal} (${(filesPassed/filesTotal*100).toFixed(1)}%)`);
  console.log(`  CSS 파일: ${cssPassed}/${cssTotal} (${(cssPassed/cssTotal*100).toFixed(1)}%)`);
  console.log(`  패키지 설정: ${packagePassed}/${packageTotal} (${(packagePassed/packageTotal*100).toFixed(1)}%)`);
  console.log(`  설정 파일: ${configPassed}/${configTotal} (${(configPassed/configTotal*100).toFixed(1)}%)`);
  console.log(`  API 연동: ${apiPassed}/${apiTotal} (${(apiPassed/apiTotal*100).toFixed(1)}%)`);
  console.log(`  테스트 파일: ${testPassed}/${testTotal} (${(testPassed/testTotal*100).toFixed(1)}%)`);

  console.log(`\n📊 전체 결과: ${totalPassed.toFixed(1)}/${totalTests} (${successRate}%)`);
  
  if (successRate >= 95) {
    console.log('🌟 우수: Frontend 구조가 완벽합니다!');
  } else if (successRate >= 85) {
    console.log('✅ 양호: Frontend 구조가 대부분 완성되었습니다.');
  } else if (successRate >= 70) {
    console.log('⚠️  보통: 일부 Frontend 파일이 누락되었습니다.');
  } else {
    console.log('❌ 미흡: Frontend 구조에 많은 개선이 필요합니다.');
  }

  // 개선 제안
  if (successRate < 100) {
    console.log('\n💡 개선 제안:');
    if (filesPassed < filesTotal) {
      console.log('  - 누락된 컴포넌트 파일들을 생성하세요');
    }
    if (cssPassed < cssTotal) {
      console.log('  - 누락된 CSS 파일들을 생성하세요');
    }
    if (configPassed < configTotal) {
      console.log('  - 설정 파일들을 확인하고 생성하세요');
    }
    if (apiPassed < apiTotal) {
      console.log('  - API 클라이언트 구현을 완료하세요');
    }
  }

  return successRate >= 85;
}

// 함수 호출
const success = runBasicFrontendTest();
process.exit(success ? 0 : 1);
