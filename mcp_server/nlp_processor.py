"""
자연어 → PlantUML 변환 프로세서

사용자의 자연어 입력을 분석하여 PlantUML 코드로 변환하는 핵심 모듈입니다.
"""

import re
import json
import logging
from typing import Dict, Any, List, Optional, Tuple
from enum import Enum
from dataclasses import dataclass

logger = logging.getLogger(__name__)


class DiagramType(Enum):
    """지원하는 다이어그램 타입"""
    SEQUENCE = "sequence"
    CLASS = "class"
    USECASE = "usecase"
    ACTIVITY = "activity"
    COMPONENT = "component"
    STATE = "state"
    ER = "er"


@dataclass
class DiagramElement:
    """다이어그램 요소"""
    type: str
    name: str
    properties: Dict[str, Any]
    relationships: List[Dict[str, Any]]


@dataclass
class ParsedInput:
    """파싱된 자연어 입력"""
    diagram_type: DiagramType
    title: Optional[str]
    elements: List[DiagramElement]
    relationships: List[Dict[str, Any]]
    metadata: Dict[str, Any]



class NaturalLanguageProcessor:
    """자연어 처리 및 PlantUML 변환 엔진"""
    
    def __init__(self):
        self.diagram_keywords = {
            DiagramType.SEQUENCE: [
                "sequence", "시퀀스", "순서", "호출", "메시지", "요청", "응답",
                "actor", "액터", "participant", "참여자", "시간순", "상호작용"
            ],
            DiagramType.CLASS: [
                "class", "클래스", "객체", "상속", "interface", "인터페이스",
                "method", "메서드", "attribute", "속성", "field", "필드"
            ],
            DiagramType.USECASE: [
                "usecase", "use case", "유스케이스", "사용자", "actor", "액터",
                "기능", "요구사항", "시스템", "사용", "목적", "goal"
            ],
            DiagramType.ACTIVITY: [
                "activity", "액티비티", "활동", "프로세스", "흐름", "workflow",
                "단계", "step", "분기", "조건", "decision", "시작", "끝"
            ]
        }

    def analyze_diagram_type(self, text: str) -> DiagramType:
        """자연어 텍스트에서 다이어그램 타입을 분석합니다."""
        text_lower = text.lower()
        scores = {}
        
        for diagram_type, keywords in self.diagram_keywords.items():
            score = sum(1 for keyword in keywords if keyword.lower() in text_lower)
            scores[diagram_type] = score
        
        if not scores or max(scores.values()) == 0:
            return DiagramType.SEQUENCE  # 기본값
        
        return max(scores.keys(), key=lambda k: scores[k])

    def extract_title(self, text: str) -> Optional[str]:
        """제목 추출"""
        patterns = [
            r"제목[은는]?\s*[\"\'](.*?)[\"\']",
            r"title[:\s]+[\"\'](.*?)[\"\']"
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1)
        return None


    def extract_elements_sequence(self, text: str) -> Tuple[List[DiagramElement], List[Dict[str, Any]]]:
        """시퀀스 다이어그램 요소 추출"""
        elements = []
        relationships = []
        
        # 액터/참여자 추출
        actors = set()
        patterns = [
            r"액터[는은]?\s*([가-힣\w\s]+)",
            r"참여자[는은]?\s*([가-힣\w\s]+)",
            r"actor[:\s]+(\w+)"
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                if match.strip():
                    actors.add(match.strip())
        
        # 액터 요소 생성
        for actor in actors:
            elements.append(DiagramElement(
                type="actor",
                name=actor,
                properties={},
                relationships=[]
            ))
        
        # 메시지/호출 관계 추출
        message_patterns = [
            r"([가-힣\w\s]+)이?\s*([가-힣\w\s]+)에게\s*([가-힣\w\s]+)을?\s*요청",
            r"([가-힣\w\s]+)이?\s*([가-힣\w\s]+)을?\s*호출"
        ]
        
        for pattern in message_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                if len(match) >= 2:
                    relationships.append({
                        "type": "message",
                        "source": match[0].strip(),
                        "target": match[1].strip(),
                        "label": match[2].strip() if len(match) > 2 else "호출"
                    })
        
        return elements, relationships


    def parse_natural_language(self, text: str) -> ParsedInput:
        """자연어 텍스트를 파싱하여 구조화된 정보로 변환"""
        logger.info(f"🔍 자연어 분석 시작: {text[:100]}...")
        
        # 다이어그램 타입 분석
        diagram_type = self.analyze_diagram_type(text)
        logger.info(f"📊 감지된 다이어그램 타입: {diagram_type.value}")
        
        # 제목 추출
        title = self.extract_title(text)
        
        # 시퀀스 다이어그램 요소 추출 (기본)
        elements, relationships = self.extract_elements_sequence(text)
        
        logger.info(f"✅ 추출 완료: {len(elements)}개 요소, {len(relationships)}개 관계")
        
        return ParsedInput(
            diagram_type=diagram_type,
            title=title,
            elements=elements,
            relationships=relationships,
            metadata={
                "original_text": text,
                "confidence": self.calculate_confidence(text, diagram_type, elements, relationships)
            }
        )

    def calculate_confidence(self, text: str, diagram_type: DiagramType, 
                           elements: List[DiagramElement], relationships: List[Dict[str, Any]]) -> float:
        """파싱 결과의 신뢰도 계산"""
        score = 0.0
        
        # 키워드 매칭 점수
        keywords = self.diagram_keywords.get(diagram_type, [])
        matched_keywords = sum(1 for keyword in keywords if keyword.lower() in text.lower())
        keyword_score = min(40.0, (matched_keywords / len(keywords)) * 40.0) if keywords else 0
        score += keyword_score
        
        # 요소 및 관계 점수
        score += min(30.0, len(elements) * 5.0)
        score += min(20.0, len(relationships) * 4.0)
        score += min(10.0, len(text.split()) / 10.0)
        
        return round(score / 100.0, 2)



class PlantUMLGenerator:
    """PlantUML 코드 생성기"""
    
    def generate_plantuml_code(self, parsed_input: ParsedInput) -> str:
        """파싱된 입력을 PlantUML 코드로 변환"""
        logger.info(f"🔨 PlantUML 코드 생성 시작: {parsed_input.diagram_type.value}")
        
        if parsed_input.diagram_type == DiagramType.SEQUENCE:
            code = self._generate_sequence_template(parsed_input)
        elif parsed_input.diagram_type == DiagramType.CLASS:
            code = self._generate_class_template(parsed_input)
        else:
            code = self._generate_sequence_template(parsed_input)  # 기본값
        
        logger.info(f"✅ PlantUML 코드 생성 완료: {len(code.splitlines())}줄")
        return code

    def _generate_sequence_template(self, parsed_input: ParsedInput) -> str:
        """시퀀스 다이어그램 코드 생성"""
        lines = ["@startuml"]
        
        if parsed_input.title:
            lines.append(f"title {parsed_input.title}")
        
        lines.append("")
        
        # 참여자 정의
        actors = [e for e in parsed_input.elements if e.type == "actor"]
        for actor in actors:
            lines.append(f"participant {actor.name}")
        
        if actors:
            lines.append("")
        
        # 메시지 시퀀스
        for rel in parsed_input.relationships:
            if rel["type"] == "message":
                label = rel.get("label", "")
                lines.append(f"{rel['source']} -> {rel['target']}: {label}")
        
        lines.append("@enduml")
        return "\n".join(lines)

    def _generate_class_template(self, parsed_input: ParsedInput) -> str:
        """클래스 다이어그램 코드 생성"""
        lines = ["@startuml"]
        
        if parsed_input.title:
            lines.append(f"title {parsed_input.title}")
        
        lines.append("")
        lines.append("class ExampleClass {")
        lines.append("  +attribute1")
        lines.append("  +method1()")
        lines.append("}")
        lines.append("@enduml")
        return "\n".join(lines)



class NLPPlantUMLConverter:
    """자연어 → PlantUML 변환 통합 클래스"""
    
    def __init__(self):
        self.nlp_processor = NaturalLanguageProcessor()
        self.plantuml_generator = PlantUMLGenerator()
    
    def convert(self, natural_language_text: str) -> Dict[str, Any]:
        """
        자연어 텍스트를 PlantUML 코드로 변환
        
        Args:
            natural_language_text: 자연어 입력 텍스트
            
        Returns:
            변환 결과 딕셔너리
        """
        try:
            logger.info(f"🚀 자연어 → PlantUML 변환 시작")
            
            # 1. 자연어 파싱
            parsed_input = self.nlp_processor.parse_natural_language(natural_language_text)
            
            # 2. PlantUML 코드 생성
            plantuml_code = self.plantuml_generator.generate_plantuml_code(parsed_input)
            
            result = {
                "success": True,
                "plantuml_code": plantuml_code,
                "diagram_type": parsed_input.diagram_type.value,
                "title": parsed_input.title,
                "elements_count": len(parsed_input.elements),
                "relationships_count": len(parsed_input.relationships),
                "confidence": parsed_input.metadata.get("confidence", 0.0),
                "metadata": {
                    "original_text": natural_language_text,
                    "elements": [{"type": e.type, "name": e.name} for e in parsed_input.elements],
                    "relationships": parsed_input.relationships
                }
            }
            
            logger.info(f"✅ 변환 완료: {parsed_input.diagram_type.value} 타입, 신뢰도 {result['confidence']}")
            return result
            
        except Exception as e:
            logger.error(f"❌ 변환 실패: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "plantuml_code": "",
                "diagram_type": "unknown",
                "confidence": 0.0,
                "metadata": {"original_text": natural_language_text}
            }


    def extract_elements_sequence(self, text: str) -> Tuple[List[DiagramElement], List[Dict[str, Any]]]:
        """시퀀스 다이어그램 요소 추출 - 개선된 버전"""
        elements = []
        relationships = []
        
        # 액터/참여자 추출 개선
        actors = set()
        
        # 명시적 액터 선언
        explicit_patterns = [
            r"액터[는은]?\s*([가-힣\w\s,]+)",
            r"참여자[는은]?\s*([가-힣\w\s,]+)",
            r"actor[:\s]+([가-힣\w\s,]+)",
            r"participant[:\s]+([가-힣\w\s,]+)"
        ]
        
        for pattern in explicit_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                # 쉼표로 구분된 여러 액터 처리
                actor_names = [name.strip() for name in match.split(',')]
                for name in actor_names:
                    if name and name not in ['이다', '입니다', '다']:
                        actors.add(name)
        
        # 암시적 액터 추출 (동작에서)
        action_patterns = [
            r"([가-힣\w\s]+)이?\s*([가-힣\w\s]+)에게?\s*([가-힣\w\s]+)을?\s*(?:요청|전송|보냄|호출)",
            r"([가-힣\w\s]+)이?\s*([가-힣\w\s]+)을?\s*(?:요청|전송|보냄|호출)"
        ]
        
        for pattern in action_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                if len(match) >= 2:
                    source = match[0].strip()
                    target = match[1].strip() if len(match) > 2 else None
                    
                    if source and len(source) < 20:  # 너무 긴 텍스트 제외
                        actors.add(source)
                    if target and len(target) < 20:
                        actors.add(target)
        
        # 액터 요소 생성
        for actor in actors:
            elements.append(DiagramElement(
                type="actor",
                name=actor,
                properties={},
                relationships=[]
            ))
        
        # 메시지/호출 관계 추출 개선
        message_patterns = [
            r"([가-힣\w\s]+)이?\s*([가-힣\w\s]+)에게?\s*([가-힣\w\s]+)을?\s*(?:요청|전송|보냄)",
            r"([가-힣\w\s]+)이?\s*([가-힣\w\s]+)을?\s*(?:호출|실행|수행)",
            r"([가-힣\w\s]+)이?\s*([가-힣\w\s]+)에게?\s*(?:응답|반환|리턴)"
        ]
        
        for pattern in message_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                if len(match) >= 2:
                    source = match[0].strip()
                    target = match[1].strip()
                    label = match[2].strip() if len(match) > 2 else "메시지"
                    
                    # 유효한 액터인지 확인
                    if source in actors and target in actors:
                        relationships.append({
                            "type": "message",
                            "source": source,
                            "target": target,
                            "label": label
                        })
        
        return elements, relationships


    def _generate_sequence_template(self, parsed_input: ParsedInput) -> str:
        """시퀀스 다이어그램 코드 생성 - 개선된 버전"""
        lines = ["@startuml"]
        
        if parsed_input.title:
            lines.append(f"title {parsed_input.title}")
            lines.append("")
        
        # 참여자 정의
        actors = [e for e in parsed_input.elements if e.type == "actor"]
        if actors:
            for actor in actors:
                # 한글 이름은 따옴표로 감싸기
                if any(ord(char) > 127 for char in actor.name):
                    lines.append(f'participant "{actor.name}"')
                else:
                    lines.append(f"participant {actor.name}")
            lines.append("")
        
        # 메시지 시퀀스
        if parsed_input.relationships:
            for rel in parsed_input.relationships:
                if rel["type"] == "message":
                    source = rel["source"]
                    target = rel["target"]
                    label = rel.get("label", "")
                    
                    # 한글 이름 처리
                    if any(ord(char) > 127 for char in source):
                        source = f'"{source}"'
                    if any(ord(char) > 127 for char in target):
                        target = f'"{target}"'
                    
                    lines.append(f"{source} -> {target}: {label}")
        else:
            # 관계가 없을 때 기본 메시지
            if len(actors) >= 2:
                actor1 = actors[0].name
                actor2 = actors[1].name
                if any(ord(char) > 127 for char in actor1):
                    actor1 = f'"{actor1}"'
                if any(ord(char) > 127 for char in actor2):
                    actor2 = f'"{actor2}"'
                lines.append(f"{actor1} -> {actor2}: 메시지")
        
        lines.append("@enduml")
        return "\n".join(lines)
