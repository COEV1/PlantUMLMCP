#!/usr/bin/env node
/**
 * 테마 기능 테스트 스크립트
 */

const fs = require('fs');
const path = require('path');

console.log('=== PlantUMLMCP 테마 기능 테스트 ===\n');

// 프론트엔드 디렉토리 경로
const frontendDir = path.join(__dirname, 'frontend', 'src');

// 필수 파일들 확인
const requiredFiles = [
  'hooks/useTheme.js',
  'components/ThemeSelector.jsx',
  'App.jsx',
  'App.css'
];

console.log('📋 필수 파일 확인...');
let allFilesExist = true;

for (const file of requiredFiles) {
  const filePath = path.join(frontendDir, file);
  if (fs.existsSync(filePath)) {
    console.log(`✅ ${file} 존재`);
  } else {
    console.log(`❌ ${file} 누락`);
    allFilesExist = false;
  }
}

// 테마 훅 내용 검증
console.log('\n📋 useTheme 훅 검증...');
try {
  const useThemeContent = fs.readFileSync(path.join(frontendDir, 'hooks/useTheme.js'), 'utf8');
  
  const checks = [
    { name: 'THEMES 상수 정의', pattern: /export const THEMES.*LIGHT.*DARK.*SYSTEM/ },
    { name: '시스템 테마 감지', pattern: /prefers-color-scheme/ },
    { name: '로컬 스토리지 저장', pattern: /localStorage.*setItem/ },
    { name: '테마 전환 애니메이션', pattern: /theme-transitioning/ },
    { name: 'useCallback 사용', pattern: /useCallback/ }
  ];

  for (const check of checks) {
    if (check.pattern.test(useThemeContent)) {
      console.log(`✅ ${check.name}`);
    } else {
      console.log(`❌ ${check.name} 누락`);
    }
  }
} catch (error) {
  console.log('❌ useTheme 파일 읽기 실패');
}

// CSS 테마 변수 검증
console.log('\n📋 CSS 테마 변수 검증...');
try {
  const cssContent = fs.readFileSync(path.join(frontendDir, 'App.css'), 'utf8');
  
  const cssChecks = [
    { name: '다크 테마 변수', pattern: /\[data-theme="dark"\]/ },
    { name: '라이트 테마 변수', pattern: /\[data-theme="light"\]/ },
    { name: '테마 전환 애니메이션', pattern: /theme-transitioning/ },
    { name: 'CSS 변수 사용', pattern: /--bg-primary/ },
    { name: '테마 토글 버튼 스타일', pattern: /theme-toggle/ }
  ];

  for (const check of cssChecks) {
    if (check.pattern.test(cssContent)) {
      console.log(`✅ ${check.name}`);
    } else {
      console.log(`❌ ${check.name} 누락`);
    }
  }
} catch (error) {
  console.log('❌ CSS 파일 읽기 실패');
}

// App.jsx 업데이트 확인
console.log('\n📋 App.jsx 테마 통합 확인...');
try {
  const appContent = fs.readFileSync(path.join(frontendDir, 'App.jsx'), 'utf8');
  
  const appChecks = [
    { name: 'useTheme 훅 import', pattern: /import.*useTheme.*from.*useTheme/ },
    { name: 'useTheme 훅 사용', pattern: /useTheme\(\)/ },
    { name: 'toggleLightDark 사용', pattern: /toggleLightDark/ },
    { name: 'appliedTheme 사용', pattern: /appliedTheme/ }
  ];

  for (const check of appChecks) {
    if (check.pattern.test(appContent)) {
      console.log(`✅ ${check.name}`);
    } else {
      console.log(`❌ ${check.name} 누락`);
    }
  }
} catch (error) {
  console.log('❌ App.jsx 파일 읽기 실패');
}

console.log('\n=== 테스트 완료 ===');

if (allFilesExist) {
  console.log('🎉 모든 필수 파일이 존재합니다!');
  console.log('💡 프론트엔드 서버를 실행하여 테마 기능을 테스트해보세요.');
  console.log('   cd frontend && npm run dev');
} else {
  console.log('⚠️  일부 파일이 누락되었습니다.');
}
