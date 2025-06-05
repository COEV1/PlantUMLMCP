/**
 * PlantUML 문법 하이라이팅 테스트
 */

import { registerPlantUMLLanguage, createCompletionItems, ALL_KEYWORDS } from '../utils/plantUMLLanguage';

describe('PlantUML 언어 정의 테스트', () => {
  
  test('키워드 배열이 올바르게 정의되어 있는지 확인', () => {
    expect(ALL_KEYWORDS).toBeDefined();
    expect(ALL_KEYWORDS.length).toBeGreaterThan(0);
    expect(ALL_KEYWORDS).toContain('@startuml');
    expect(ALL_KEYWORDS).toContain('@enduml');
    expect(ALL_KEYWORDS).toContain('participant');
    expect(ALL_KEYWORDS).toContain('class');
  });

  test('Monaco Editor 언어 등록 함수 테스트', () => {
    // Mock Monaco 객체
    const mockMonaco = {
      languages: {
        getLanguages: jest.fn(() => []),
        register: jest.fn(),
        setMonarchTokensProvider: jest.fn(),
        registerCompletionItemProvider: jest.fn(),
        registerDocumentFormattingEditProvider: jest.fn()
      }
    };

    // 언어 등록 실행
    registerPlantUMLLanguage(mockMonaco);

    // 등록 함수들이 호출되었는지 확인
    expect(mockMonaco.languages.register).toHaveBeenCalledWith({ id: 'plantuml' });
    expect(mockMonaco.languages.setMonarchTokensProvider).toHaveBeenCalled();
  });

  test('자동완성 아이템 생성 테스트', () => {
    const mockMonaco = {
      languages: {
        CompletionItemKind: {
          Snippet: 1,
          Keyword: 2
        },
        CompletionItemInsertTextRule: {
          InsertAsSnippet: 1
        }
      }
    };

    const items = createCompletionItems(mockMonaco);
    
    expect(items).toBeDefined();
    expect(items.length).toBeGreaterThan(0);
    
    // @startuml 템플릿이 포함되어 있는지 확인
    const startUmlItem = items.find(item => item.label === '@startuml');
    expect(startUmlItem).toBeDefined();
    expect(startUmlItem.insertText).toContain('@enduml');
  });

  test('PlantUML 토크나이저 정의 확인', () => {
    const { PLANTUML_TOKENIZER } = require('../utils/plantUMLLanguage');
    
    expect(PLANTUML_TOKENIZER).toBeDefined();
    expect(PLANTUML_TOKENIZER.tokenizer).toBeDefined();
    expect(PLANTUML_TOKENIZER.tokenizer.root).toBeDefined();
    expect(Array.isArray(PLANTUML_TOKENIZER.tokenizer.root)).toBe(true);
  });
});
