#!/usr/bin/env python3
"""
로컬 파일 시스템 연동 기능 테스트
"""

import asyncio
import aiohttp
import json
from pathlib import Path

# 테스트 설정
BASE_URL = "http://localhost:8002"
API_BASE = f"{BASE_URL}/api/local-files"

async def test_local_file_system():
    """로컬 파일 시스템 연동 기능 종합 테스트"""
    
    async with aiohttp.ClientSession() as session:
        
        print("🚀 PlantUMLMCP 로컬 파일 시스템 연동 테스트 시작")
        print("=" * 60)
        
        # 1. 워크스페이스 초기화 테스트
        print("\n1️⃣ 워크스페이스 초기화 테스트")
        try:
            async with session.post(f"{API_BASE}/workspace/initialize") as response:
                result = await response.json()
                print(f"   ✅ 워크스페이스 초기화: {result['status']}")
                print(f"   📁 워크스페이스 경로: {result['workspace_path']}")
        except Exception as e:
            print(f"   ❌ 워크스페이스 초기화 실패: {e}")
        
        # 2. 프로젝트 생성 테스트
        print("\n2️⃣ 프로젝트 생성 테스트")
        test_projects = [
            {"name": "Test Project 1", "description": "첫 번째 테스트 프로젝트"},
            {"name": "Enterprise Architecture", "description": "기업 아키텍처 다이어그램"},
            {"name": "API Documentation", "description": "API 시퀀스 다이어그램"}
        ]
        
        for project in test_projects:
            try:
                async with session.post(f"{API_BASE}/projects", json=project) as response:
                    result = await response.json()
                    print(f"   ✅ 프로젝트 생성: '{project['name']}' - {result['status']}")
            except Exception as e:
                print(f"   ❌ 프로젝트 생성 실패: '{project['name']}' - {e}")
        
        # 3. 프로젝트 목록 조회 테스트
        print("\n3️⃣ 프로젝트 목록 조회 테스트")
        try:
            async with session.get(f"{API_BASE}/projects") as response:
                result = await response.json()
                print(f"   ✅ 프로젝트 목록 조회: {result['status']}")
                print(f"   📊 총 프로젝트 수: {len(result['projects'])}")
                for project in result['projects']:
                    print(f"      - {project['name']} (ID: {project['id']})")
        except Exception as e:
            print(f"   ❌ 프로젝트 목록 조회 실패: {e}")
        
        # 4. 프로젝트 전환 테스트
        print("\n4️⃣ 프로젝트 전환 테스트")
        try:
            switch_data = {"project_id": "test_project_1"}
            async with session.post(f"{API_BASE}/projects/switch", json=switch_data) as response:
                result = await response.json()
                print(f"   ✅ 프로젝트 전환: {result['status']}")
                print(f"   🔄 현재 프로젝트: {result['current_project']['name']}")
        except Exception as e:
            print(f"   ❌ 프로젝트 전환 실패: {e}")
        
        # 5. 파일 저장 테스트
        print("\n5️⃣ 파일 저장 테스트")
        test_files = [
            {
                "project_id": "test_project_1",
                "file_path": "diagrams/sequence_example.puml",
                "content": """@startuml
title API 호출 시퀀스

actor Client
participant API
participant Database

Client -> API: HTTP Request
API -> Database: Query Data
Database -> API: Return Results
API -> Client: HTTP Response
@enduml"""
            },
            {
                "project_id": "test_project_1", 
                "file_path": "diagrams/class_example.puml",
                "content": """@startuml
title 클래스 다이어그램 예제

class User {
  -id: Long
  -name: String
  -email: String
  +getName(): String
  +setName(name: String): void
}

class Order {
  -id: Long
  -orderDate: Date
  -totalAmount: BigDecimal
  +calculateTotal(): BigDecimal
}

User ||--o{ Order : places
@enduml"""
            }
        ]
        
        for file_data in test_files:
            try:
                async with session.post(f"{API_BASE}/projects/test_project_1/files/save", 
                                      json=file_data) as response:
                    result = await response.json()
                    print(f"   ✅ 파일 저장: {file_data['file_path']} - {result['status']}")
                    print(f"      📄 파일 크기: {result['metadata']['size']} bytes")
            except Exception as e:
                print(f"   ❌ 파일 저장 실패: {file_data['file_path']} - {e}")
        
        # 6. 파일 목록 조회 테스트
        print("\n6️⃣ 파일 목록 조회 테스트")
        try:
            async with session.get(f"{API_BASE}/projects/test_project_1/files") as response:
                files = await response.json()
                print(f"   ✅ 파일 목록 조회 완료")
                print(f"   📂 총 항목 수: {len(files)}")
                for file_info in files:
                    if file_info.get('is_file'):
                        print(f"      📄 {file_info['name']} ({file_info['size']} bytes)")
                    else:
                        print(f"      📁 {file_info['name']}/")
        except Exception as e:
            print(f"   ❌ 파일 목록 조회 실패: {e}")
        
        # 7. 파일 읽기 테스트
        print("\n7️⃣ 파일 읽기 테스트")
        try:
            params = {"file_path": "diagrams/sequence_example.puml"}
            async with session.get(f"{API_BASE}/projects/test_project_1/files/content", 
                                 params=params) as response:
                result = await response.json()
                print(f"   ✅ 파일 읽기: {result['status']}")
                print(f"   📄 파일명: {result['metadata']['name']}")
                print(f"   📊 줄 수: {result['metadata']['line_count']}")
                print(f"   🔧 다이어그램 타입: {result['metadata'].get('diagram_type', 'unknown')}")
        except Exception as e:
            print(f"   ❌ 파일 읽기 실패: {e}")
        
        # 8. 워크스페이스 상태 조회 테스트
        print("\n8️⃣ 워크스페이스 상태 조회 테스트")
        try:
            async with session.get(f"{API_BASE}/workspace/status") as response:
                result = await response.json()
                print(f"   ✅ 워크스페이스 상태 조회: {result['status']}")
                print(f"   📊 총 프로젝트: {result['total_projects']}")
                print(f"   📄 총 파일: {result['total_files']}")
                print(f"   💾 총 크기: {result['total_size_mb']} MB")
        except Exception as e:
            print(f"   ❌ 워크스페이스 상태 조회 실패: {e}")
        
        # 9. 프로젝트 통계 조회 테스트
        print("\n9️⃣ 프로젝트 통계 조회 테스트")
        try:
            async with session.get(f"{API_BASE}/projects/test_project_1/statistics") as response:
                result = await response.json()
                print(f"   ✅ 프로젝트 통계 조회: {result['status']}")
                print(f"   📄 파일 수: {result['total_files']}")
                print(f"   📂 폴더 수: {result['total_directories']}")
                print(f"   🎨 PlantUML 파일: {result['plantuml_files']}")
                print(f"   📊 다이어그램 타입: {json.dumps(result['diagram_types'], ensure_ascii=False)}")
        except Exception as e:
            print(f"   ❌ 프로젝트 통계 조회 실패: {e}")
        
        # 10. 백업 생성 테스트
        print("\n🔟 백업 생성 테스트")
        try:
            backup_data = {
                "project_id": "test_project_1",
                "file_path": "diagrams/sequence_example.puml"
            }
            async with session.post(f"{API_BASE}/projects/test_project_1/files/backup", 
                                  json=backup_data) as response:
                result = await response.json()
                print(f"   ✅ 백업 생성: {result['status']}")
                print(f"   💾 백업 파일: {result['backup_filename']}")
        except Exception as e:
            print(f"   ❌ 백업 생성 실패: {e}")
        
        print("\n" + "=" * 60)
        print("🎉 로컬 파일 시스템 연동 테스트 완료!")
        print("✨ 모든 기능이 정상적으로 작동하는지 확인해주세요.")


async def test_error_handling():
    """에러 처리 테스트"""
    
    print("\n🔍 에러 처리 테스트")
    print("-" * 40)
    
    async with aiohttp.ClientSession() as session:
        
        # 1. 존재하지 않는 프로젝트 접근
        print("1. 존재하지 않는 프로젝트 접근 테스트")
        try:
            async with session.get(f"{API_BASE}/projects/nonexistent/files") as response:
                if response.status == 404 or response.status == 500:
                    print("   ✅ 적절한 에러 응답 반환됨")
                else:
                    print(f"   ⚠️  예상하지 못한 응답: {response.status}")
        except Exception as e:
            print(f"   ✅ 예외 처리 정상: {type(e).__name__}")
        
        # 2. 잘못된 파일 경로
        print("2. 존재하지 않는 파일 읽기 테스트")
        try:
            params = {"file_path": "nonexistent/file.puml"}
            async with session.get(f"{API_BASE}/projects/default/files/content", 
                                 params=params) as response:
                if response.status == 404 or response.status == 500:
                    print("   ✅ 적절한 에러 응답 반환됨")
                else:
                    print(f"   ⚠️  예상하지 못한 응답: {response.status}")
        except Exception as e:
            print(f"   ✅ 예외 처리 정상: {type(e).__name__}")
        
        # 3. 잘못된 JSON 형식
        print("3. 잘못된 요청 데이터 테스트")
        try:
            invalid_data = {"invalid": "data"}
            async with session.post(f"{API_BASE}/projects", json=invalid_data) as response:
                if response.status >= 400:
                    print("   ✅ 적절한 에러 응답 반환됨")
                else:
                    print(f"   ⚠️  예상하지 못한 응답: {response.status}")
        except Exception as e:
            print(f"   ✅ 예외 처리 정상: {type(e).__name__}")


if __name__ == "__main__":
    print("🧪 PlantUMLMCP 로컬 파일 시스템 연동 테스트")
    print("📝 서버가 http://localhost:8000 에서 실행 중인지 확인하세요.")
    
    try:
        # 메인 테스트 실행
        asyncio.run(test_local_file_system())
        
        # 에러 처리 테스트
        asyncio.run(test_error_handling())
        
    except KeyboardInterrupt:
        print("\n⏹️  테스트 중단됨")
    except Exception as e:
        print(f"\n❌ 테스트 실행 중 오류 발생: {e}")
        print("💡 서버가 실행 중인지 확인하고 다시 시도해주세요.")
