/**
 * 다이어그램 내보내기 API 테스트
 */

const API_BASE_URL = 'http://localhost:8000';

async function testExportAPI() {
    console.log('=== 다이어그램 내보내기 API 테스트 ===\n');
    
    const testCode = `@startuml
Alice -> Bob: Hello World!
Bob -> Alice: Hi there!
note left: This is a test note
@enduml`;

    const formats = ['svg', 'png', 'txt'];
    
    for (const format of formats) {
        console.log(`📋 ${format.toUpperCase()} 형식 테스트...`);
        
        try {
            const response = await fetch(`${API_BASE_URL}/api/plantuml/export`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    code: testCode,
                    format: format
                })
            });
            
            const result = await response.json();
            
            if (result.success) {
                console.log(`✅ ${format.toUpperCase()} 내보내기 성공!`);
                console.log(`   - 데이터 크기: ${result.size} bytes`);
                console.log(`   - MIME 타입: ${result.mime_type}`);
                console.log(`   - 타임스탬프: ${result.timestamp}`);
                
                // 실제 파일 다운로드 테스트
                if (result.data) {
                    downloadFile(result.data, `test_diagram.${format}`, format, result.mime_type);
                    console.log(`   - 파일 다운로드 완료: test_diagram.${format}`);
                }
            } else {
                console.log(`❌ ${format.toUpperCase()} 내보내기 실패!`);
                console.log(`   - 오류: ${result.error}`);
            }
            
        } catch (error) {
            console.log(`❌ ${format.toUpperCase()} 테스트 중 오류: ${error.message}`);
        }
        
        console.log('');
    }
    
    console.log('=== 테스트 완료 ===');
}

function downloadFile(data, filename, format, mimeType) {
    let blob;
    
    if (format === 'png') {
        // PNG는 base64로 인코딩되어 있으므로 디코딩
        const binaryString = atob(data);
        const bytes = new Uint8Array(binaryString.length);
        for (let i = 0; i < binaryString.length; i++) {
            bytes[i] = binaryString.charCodeAt(i);
        }
        blob = new Blob([bytes], { type: mimeType || 'image/png' });
    } else {
        // SVG, TXT는 텍스트 데이터
        blob = new Blob([data], { type: mimeType || 'text/plain' });
    }

    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
}

// 테스트 실행
testExportAPI();
