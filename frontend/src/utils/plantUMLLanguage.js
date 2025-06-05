/**
 * PlantUML Monaco Editor 언어 정의 및 고급 문법 하이라이팅
 */

// PlantUML 키워드 정의
export const PLANTUML_KEYWORDS = {
  // 기본 구조
  structure: [
    '@startuml', '@enduml', '@startmindmap', '@endmindmap',
    '@startsalt', '@endsalt', '@startgantt', '@endgantt'
  ],
  
  // 시퀀스 다이어그램
  sequence: [
    'participant', 'actor', 'boundary', 'control', 'entity', 'database', 
    'collections', 'queue', 'activate', 'deactivate', 'destroy', 'create',
    'autonumber', 'hide', 'show', 'box', 'end box', 'group', 'else'
  ],
  
  // 클래스 다이어그램
  class: [
    'class', 'interface', 'abstract', 'enum', 'annotation', 'circle',
    'diamond', 'extends', 'implements', 'package', 'namespace'
  ],
  
  // 유스케이스 다이어그램
  usecase: [
    'usecase', 'actor', 'rectangle', 'folder', 'frame', 'cloud', 'node'
  ],
  
  // 액티비티 다이어그램
  activity: [
    'start', 'stop', 'end', 'kill', 'detach', 'if', 'then', 'endif',
    'while', 'endwhile', 'repeat', 'backward', 'fork', 'join'
  ],
  
  // 상태 및 스타일링
  state: ['state', 'hide', 'show', 'direction', 'scale'],
  styling: [
    'title', 'header', 'footer', 'legend', 'caption', 'skinparam'
  ],
  
  // 지시어 및 공통
  directives: ['!theme', '!include', '!define', '!function'],
  common: ['as', 'alias', 'note', 'top', 'bottom', 'left', 'right']
};
// 모든 키워드를 하나의 배열로 합치기
export const ALL_KEYWORDS = Object.values(PLANTUML_KEYWORDS).flat();

// PlantUML 연산자
export const PLANTUML_OPERATORS = [
  // 화살표
  '->', '-->', '<-', '<--', '<->', '<-->', '->>', '<<-',
  '..>', '<..', '.>', '<.', 'o->', '<-o', '*->', '<-*',
  
  // 방향 화살표
  '-up->', '-down->', '-left->', '-right->',
  '-u->', '-d->', '-l->', '-r->',
  
  // 관계 및 연결
  '||--||', '||..||', '||==||', '}o--o{', '}|..|{',
  '--|>', '<|--', '-|>', '<|-',
  
  // 논리 연산자
  '==', '!=', '<', '>', '<=', '>=', '&&', '||', '!', '|', '&'
];

// PlantUML 내장 타입 및 키워드
export const PLANTUML_BUILTINS = [
  // 가시성 및 수식어
  'public', 'private', 'protected', 'package',
  'static', 'final', 'abstract', 'synchronized', 'native',
  
  // 기본 타입
  'void', 'boolean', 'true', 'false', 'null',
  'byte', 'short', 'int', 'long', 'float', 'double', 'char',
  'String', 'Object', 'Class',
  
  // 컬렉션
  'List', 'Map', 'Set', 'Collection', 'Array', 'Vector', 'HashMap',
  
  // 주요 색상
  'AliceBlue', 'Black', 'Blue', 'Brown', 'Cyan', 'Gray', 'Green',
  'Orange', 'Pink', 'Purple', 'Red', 'White', 'Yellow'
];

// 테마 목록
export const PLANTUML_THEMES = [
  'plain', 'amiga', 'aws-orange', 'blueprint', 'cerulean',
  'lightgray', 'mars', 'materia', 'metal', 'minty',
  'sandstone', 'silver', 'sketchy', 'toy', 'vibrant'
];

/**
 * Monaco Editor용 PlantUML 언어 토크나이저 정의
 */
export const PLANTUML_TOKENIZER = {
  keywords: ALL_KEYWORDS,
  operators: PLANTUML_OPERATORS,
  builtins: PLANTUML_BUILTINS,
  themes: PLANTUML_THEMES,
  
  tokenizer: {
    root: [
      // 시작/종료 태그
      [/@(start|end)\w+/, 'keyword.control.plantuml'],
      
      // 지시어 (!로 시작)
      [/!(theme|include|define|function|procedure|return)\b/, 'keyword.directive.plantuml'],
      
      // 구조 키워드
      [/\b(participant|actor|class|interface|usecase|component|state)\b/, 'keyword.declaration.plantuml'],
      
      // 액션 키워드
      [/\b(activate|deactivate|note|hide|show)\b/, 'keyword.action.plantuml'],
      
      // 제어 키워드
      [/\b(if|then|else|endif|while|loop|start|stop|end)\b/, 'keyword.control.plantuml'],
      
      // 방향 키워드
      [/\b(top|bottom|left|right|up|down)\b/, 'keyword.direction.plantuml'],
      
      // 화살표 패턴
      [/(-->|<--|<->|\.\.>|<\.\.|o->|<-o|\*->|<-\*|->|<-)/, 'operator.arrow.plantuml'],
      
      // 색상 (RGB Hex)
      [/#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b/, 'constant.other.color.plantuml'],
      
      // 스타일링 키워드
      [/\b(title|header|footer|skinparam|style)\b/, 'keyword.style.plantuml'],
      
      // 내장 타입
      [/\b(void|boolean|true|false|null|String|int|long)\b/, 'type.identifier.plantuml'],
      
      // 문자열
      [/"([^"\\]|\\.)*$/, 'string.invalid.plantuml'],
      [/"/, 'string.plantuml', '@string_double'],
      [/'/, 'string.plantuml', '@string_single'],
      
      // 숫자
      [/\b\d+(\.\d+)?\b/, 'constant.numeric.plantuml'],
      
      // 주석
      [/'.*$/, 'comment.line.plantuml'],
      [/\/\/.*$/, 'comment.line.plantuml'],
      [/\/\*/, 'comment.block.plantuml', '@comment_block'],
      
      // 스테레오타입
      [/<<.*?>>/, 'constant.other.stereotype.plantuml'],
      
      // 식별자
      [/[a-zA-Z_]\w*/, {
        cases: {
          '@keywords': 'keyword.plantuml',
          '@builtins': 'type.identifier.plantuml',
          '@default': 'identifier.plantuml'
        }
      }],
      
      // 구분자
      [/[{}()\[\]]/, 'delimiter.bracket.plantuml'],
      [/[,;:]/, 'delimiter.plantuml']
    ]
  }
};

    string_double: [
      [/[^\\"]+/, 'string.plantuml'],
      [/\\./, 'string.escape.plantuml'],
      [/"/, 'string.plantuml', '@pop']
    ],
    
    string_single: [
      [/[^\\']+/, 'string.plantuml'],
      [/\\./, 'string.escape.plantuml'],
      [/'/, 'string.plantuml', '@pop']
    ],
    
    comment_block: [
      [/[^\/*]+/, 'comment.block.plantuml'],
      [/\*\//, 'comment.block.plantuml', '@pop'],
      [/[\/*]/, 'comment.block.plantuml']
    ]
  }
};

/**
 * PlantUML 언어 등록 함수
 */
export const registerPlantUMLLanguage = (monaco) => {
  // 이미 등록된 경우 스킵
  if (monaco.languages.getLanguages().find(lang => lang.id === 'plantuml')) {
    return;
  }
  
  // 언어 등록
  monaco.languages.register({ id: 'plantuml' });
  
  // 토크나이저 설정
  monaco.languages.setMonarchTokensProvider('plantuml', PLANTUML_TOKENIZER);
  
  console.log('PlantUML 언어가 Monaco Editor에 등록되었습니다.');
};

/**
 * PlantUML 자동완성 아이템 생성
 */
export const createCompletionItems = (monaco) => {
  const items = [];
  
  // 기본 구조
  items.push({
    label: '@startuml',
    kind: monaco.languages.CompletionItemKind.Snippet,
    insertText: '@startuml\n${1:Title}\n\n$0\n@enduml',
    insertTextRules: monaco.languages.CompletionItemInsertTextRule.InsertAsSnippet,
    documentation: 'PlantUML 다이어그램 시작 템플릿'
  });
  
  // 키워드 자동완성
  ALL_KEYWORDS.forEach(keyword => {
    items.push({
      label: keyword,
      kind: monaco.languages.CompletionItemKind.Keyword,
      insertText: keyword,
      documentation: `PlantUML 키워드: ${keyword}`
    });
  });
  
  return items;
};
