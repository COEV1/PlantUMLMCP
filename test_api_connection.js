#!/usr/bin/env node

// Frontend-Backend API 연동 테스트 스크립트
const axios = require('axios');

const API_BASE_URL = 'http://127.0.0.1:8000';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

async function testAPIConnection() {
  console.log('🚀 PlantUMLMCP API 연동 테스트 시작\n');
  
  const tests = [
    {
      name: '헬스체크',
      url: '/api/health',
      method: 'GET'
    },
    {
      name: 'PlantUML 엔진 테스트',
      url: '/api/plantuml/test',
      method: 'GET'
    },
    {
      name: 'PlantUML 렌더링',
      url: '/api/plantuml/render',
      method: 'POST',
      data: {
        code: '@startuml\nAlice -> Bob: Hello\n@enduml',
        format: 'svg'
      }
    },
    {
      name: '워크스페이스 초기화',
      url: '/api/local-files/workspace/initialize',
      method: 'POST'
    }
  ];

  let passed = 0;
  let failed = 0;

  for (const test of tests) {
    try {
      console.log(`📋 ${test.name} 테스트 중...`);
      
      let response;
      if (test.method === 'GET') {
        response = await apiClient.get(test.url);
      } else {
        response = await apiClient.post(test.url, test.data || {});
      }
      
      console.log(`✅ ${test.name}: 성공 (${response.status})`);
      console.log(`   데이터: ${JSON.stringify(response.data).substring(0, 100)}...`);
      passed++;
      
    } catch (error) {
      console.log(`❌ ${test.name}: 실패`);
      console.log(`   오류: ${error.message}`);
      if (error.response) {
        console.log(`   상태: ${error.response.status}`);
        console.log(`   응답: ${JSON.stringify(error.response.data)}`);
      }
      failed++;
    }
    console.log('');
  }

  console.log('📊 테스트 결과 요약:');
  console.log(`✅ 성공: ${passed}개`);
  console.log(`❌ 실패: ${failed}개`);
  console.log(`📈 성공률: ${Math.round((passed / (passed + failed)) * 100)}%`);
  
  if (failed === 0) {
    console.log('\n🎉 모든 API 연동 테스트가 성공했습니다!');
    console.log('Frontend-Backend 통신이 정상적으로 작동합니다.');
  } else {
    console.log('\n⚠️  일부 테스트가 실패했습니다. 로그를 확인해주세요.');
  }
}

// 테스트 실행
testAPIConnection().catch(console.error);
