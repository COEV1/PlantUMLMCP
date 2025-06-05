"""
PlantUML 코드 분석 및 설명 생성기

기존 PlantUML 코드를 분석하여 자연어 설명과 개선 제안을 생성하는 모듈입니다.
Task-202의 핵심 구현체로서 AI와의 양방향 협업을 가능하게 합니다.
"""

import re
import logging
from typing import Dict, Any, List, Optional, Tuple
from enum import Enum
from dataclasses import dataclass

logger = logging.getLogger(__name__)


class DiagramType(Enum):
    """PlantUML 다이어그램 타입"""
    SEQUENCE = "sequence"
    CLASS = "class"
    USECASE = "usecase"
    ACTIVITY = "activity"
    COMPONENT = "component"
    DEPLOYMENT = "deployment"
    STATE = "state"
    OBJECT = "object"
    TIMING = "timing"
    NETWORK = "network"
    MINDMAP = "mindmap"
    WBS = "wbs"
    GANTT = "gantt"
    ER = "er"
    UNKNOWN = "unknown"


@dataclass
class ParsedElement:
    """파싱된 PlantUML 요소"""
    type: str
    name: str
    properties: Dict[str, Any]
    line_number: int
    raw_text: str


@dataclass
class ParsedRelationship:
    """파싱된 관계"""
    type: str
    source: str
    target: str
    label: Optional[str]
    line_number: int
    raw_text: str


@dataclass
class AnalysisResult:
    """PlantUML 코드 분석 결과"""
    diagram_type: DiagramType
    title: Optional[str]
    elements: List[ParsedElement]
    relationships: List[ParsedRelationship]
    metadata: Dict[str, Any]
    issues: List[Dict[str, Any]]
    suggestions: List[Dict[str, Any]]


class PlantUMLParser:
    """PlantUML 코드 파서"""
    
    def __init__(self):
        # 다이어그램 타입 감지 패턴
        self.diagram_patterns = {
            DiagramType.SEQUENCE: [r'@startuml(?:\s+sequence)?', r'participant', r'actor', r'->', r'<-'],
            DiagramType.CLASS: [r'class\s+\w+', r'interface\s+\w+', r'extends', r'implements', r'\|\|--', r'\*--'],
            DiagramType.USECASE: [r'actor\s+\w+', r'usecase\s+\w+', r'-->', r'\.\.>'],
            DiagramType.ACTIVITY: [r'@startuml\s+activity', r'start', r'stop', r':', r'if\s*\(', r'endif'],
            DiagramType.COMPONENT: [r'component\s+\w+', r'package\s+\w+', r'interface\s+\w+'],
            DiagramType.STATE: [r'state\s+\w+', r'\[?\*\]?', r'-->', r':'],
        }
        
        # 요소 추출 패턴
        self.element_patterns = {
            "participant": r'participant\s+(["\']?)([^"\']+)\1(?:\s+as\s+(\w+))?',
            "actor": r'actor\s+(["\']?)([^"\']+)\1(?:\s+as\s+(\w+))?',
            "class": r'class\s+(["\']?)([^"\']+)\1(?:\s*\{([^}]*)\})?',
            "interface": r'interface\s+(["\']?)([^"\']+)\1(?:\s*\{([^}]*)\})?',
            "usecase": r'usecase\s+(["\']?)([^"\']+)\1(?:\s+as\s+(\w+))?',
            "component": r'component\s+(["\']?)([^"\']+)\1(?:\s+as\s+(\w+))?',
            "state": r'state\s+(["\']?)([^"\']+)\1(?:\s+as\s+(\w+))?',
            "title": r'title\s+(.+)',
            "note": r'note\s+(left|right|top|bottom|over)\s*(?:of\s+([^:]+))?\s*:\s*(.+)'
        }
        
        # 관계 추출 패턴
        self.relationship_patterns = {
            "message": r'([^-\s]+)\s*(-+>|<-+)\s*([^:]+)(?:\s*:\s*(.+))?',
            "inheritance": r'([^-\s]+)\s*(<\|\|?--?)\s*([^-\s]+)',
            "composition": r'([^-\s]+)\s*(\*--?)\s*([^-\s]+)',
            "aggregation": r'([^-\s]+)\s*(o--?)\s*([^-\s]+)',
            "association": r'([^-\s]+)\s*(--?)\s*([^-\s]+)',
            "dependency": r'([^-\s]+)\s*(\.\.>)\s*([^-\s]+)',
            "realization": r'([^-\s]+)\s*(<\|\.\.\|?)\s*([^-\s]+)'
        }

    def detect_diagram_type(self, plantuml_code: str) -> DiagramType:
        """PlantUML 코드에서 다이어그램 타입 감지"""
        code_lower = plantuml_code.lower()
        scores = {}
        
        for diagram_type, patterns in self.diagram_patterns.items():
            score = 0
            for pattern in patterns:
                matches = re.findall(pattern, code_lower, re.IGNORECASE | re.MULTILINE)
                score += len(matches)
            scores[diagram_type] = score
        
        if not scores or max(scores.values()) == 0:
            return DiagramType.UNKNOWN
        
        return max(scores.keys(), key=lambda k: scores[k])

    def extract_elements(self, plantuml_code: str) -> List[ParsedElement]:
        """PlantUML 코드에서 요소들 추출"""
        elements = []
        lines = plantuml_code.split('\n')
        
        for line_num, line in enumerate(lines, 1):
            line = line.strip()
            if not line or line.startswith('//') or line.startswith("'"):
                continue
            
            # 각 패턴으로 요소 추출 시도
            for element_type, pattern in self.element_patterns.items():
                matches = re.findall(pattern, line, re.IGNORECASE)
                for match in matches:
                    if isinstance(match, tuple):
                        name = match[1] if len(match) > 1 else match[0]
                        alias = match[2] if len(match) > 2 else None
                        content = match[3] if len(match) > 3 else None
                    else:
                        name = match
                        alias = None
                        content = None
                    
                    elements.append(ParsedElement(
                        type=element_type,
                        name=name.strip(),
                        properties={
                            "alias": alias,
                            "content": content,
                            "line": line
                        },
                        line_number=line_num,
                        raw_text=line
                    ))
        
        return elements

    def extract_relationships(self, plantuml_code: str) -> List[ParsedRelationship]:
        """PlantUML 코드에서 관계들 추출"""
        relationships = []
        lines = plantuml_code.split('\n')
        
        for line_num, line in enumerate(lines, 1):
            line = line.strip()
            if not line or line.startswith('//') or line.startswith("'"):
                continue
            
            # 각 관계 패턴으로 추출 시도
            for rel_type, pattern in self.relationship_patterns.items():
                matches = re.findall(pattern, line, re.IGNORECASE)
                for match in matches:
                    if len(match) >= 3:
                        source = match[0].strip().strip('"\'')
                        arrow = match[1].strip()
                        target = match[2].strip().strip('"\'')
                        label = match[3].strip() if len(match) > 3 and match[3] else None
                        
                        relationships.append(ParsedRelationship(
                            type=rel_type,
                            source=source,
                            target=target,
                            label=label,
                            line_number=line_num,
                            raw_text=line
                        ))
        
        return relationships

    def parse(self, plantuml_code: str) -> AnalysisResult:
        """PlantUML 코드 전체 파싱"""
        logger.info("🔍 PlantUML 코드 분석 시작...")
        
        # 다이어그램 타입 감지
        diagram_type = self.detect_diagram_type(plantuml_code)
        
        # 요소 및 관계 추출
        elements = self.extract_elements(plantuml_code)
        relationships = self.extract_relationships(plantuml_code)
        
        # 제목 추출
        title = None
        title_match = re.search(r'title\s+(.+)', plantuml_code, re.IGNORECASE)
        if title_match:
            title = title_match.group(1).strip()
        
        # 메타데이터 계산
        metadata = {
            "total_lines": len(plantuml_code.split('\n')),
            "non_empty_lines": len([line for line in plantuml_code.split('\n') if line.strip()]),
            "element_count": len(elements),
            "relationship_count": len(relationships),
            "complexity_score": self.calculate_complexity(elements, relationships)
        }
        
        logger.info(f"✅ 분석 완료: {diagram_type.value} 타입, {len(elements)}개 요소, {len(relationships)}개 관계")
        
        return AnalysisResult(
            diagram_type=diagram_type,
            title=title,
            elements=elements,
            relationships=relationships,
            metadata=metadata,
            issues=[],
            suggestions=[]
        )

    def calculate_complexity(self, elements: List[ParsedElement], relationships: List[ParsedRelationship]) -> float:
        """다이어그램 복잡도 계산"""
        element_score = len(elements) * 1.0
        relationship_score = len(relationships) * 1.5
        
        # 요소 타입별 가중치
        type_weights = {
            "class": 2.0,
            "interface": 1.8,
            "component": 1.5,
            "actor": 1.0,
            "participant": 1.0
        }
        
        weighted_element_score = sum(
            type_weights.get(element.type, 1.0) for element in elements
        )
        
        total_score = weighted_element_score + relationship_score
        return round(total_score, 2)



class PlantUMLExplainer:
    """PlantUML 코드 자연어 설명 생성기"""
    
    def __init__(self):
        self.description_templates = {
            DiagramType.SEQUENCE: {
                "intro": "이 시퀀스 다이어그램은 {actors}간의 상호작용을 보여줍니다.",
                "actors": "참여자는 {actor_list}입니다.",
                "flows": "주요 흐름은 다음과 같습니다:",
                "messages": "- {source}가 {target}에게 {message}를 전송합니다."
            },
            DiagramType.CLASS: {
                "intro": "이 클래스 다이어그램은 {classes}의 구조와 관계를 나타냅니다.",
                "classes": "주요 클래스는 {class_list}입니다.",
                "relationships": "클래스 간 관계:",
                "inheritance": "- {child}는 {parent}를 상속합니다."
            },
            DiagramType.USECASE: {
                "intro": "이 유스케이스 다이어그램은 {actors}의 시스템 사용 방법을 보여줍니다.",
                "actors": "주요 액터는 {actor_list}입니다.",
                "usecases": "제공되는 기능은 {usecase_list}입니다."
            }
        }

    def generate_explanation(self, analysis: AnalysisResult) -> str:
        """분석 결과를 바탕으로 자연어 설명 생성"""
        if analysis.diagram_type == DiagramType.UNKNOWN:
            return "분석할 수 없는 다이어그램 형식입니다."
        
        explanation_parts = []
        
        # 제목이 있으면 먼저 언급
        if analysis.title:
            explanation_parts.append(f'"{analysis.title}"라는 제목의 다이어그램입니다.')
        
        # 다이어그램 타입별 설명
        if analysis.diagram_type == DiagramType.SEQUENCE:
            explanation_parts.extend(self._explain_sequence(analysis))
        elif analysis.diagram_type == DiagramType.CLASS:
            explanation_parts.extend(self._explain_class(analysis))
        elif analysis.diagram_type == DiagramType.USECASE:
            explanation_parts.extend(self._explain_usecase(analysis))
        else:
            explanation_parts.append(f"{analysis.diagram_type.value} 다이어그램입니다.")
        
        # 복잡도 정보
        complexity = analysis.metadata.get("complexity_score", 0)
        if complexity > 10:
            explanation_parts.append("이 다이어그램은 상당히 복잡한 구조를 가지고 있습니다.")
        elif complexity > 5:
            explanation_parts.append("이 다이어그램은 중간 정도의 복잡도를 가지고 있습니다.")
        else:
            explanation_parts.append("이 다이어그램은 비교적 단순한 구조입니다.")
        
        return " ".join(explanation_parts)

    def _explain_sequence(self, analysis: AnalysisResult) -> List[str]:
        """시퀀스 다이어그램 설명"""
        parts = []
        
        # 참여자 정보
        actors = [e for e in analysis.elements if e.type in ["participant", "actor"]]
        if actors:
            actor_names = [f'"{actor.name}"' for actor in actors]
            parts.append(f"참여자는 {', '.join(actor_names)}입니다.")
        
        # 메시지 흐름
        if analysis.relationships:
            parts.append("주요 상호작용:")
            for rel in analysis.relationships[:5]:  # 처음 5개만
                if rel.label:
                    parts.append(f"- {rel.source}가 {rel.target}에게 '{rel.label}'를 전송합니다.")
                else:
                    parts.append(f"- {rel.source}와 {rel.target} 간 통신이 발생합니다.")
        
        return parts

    def _explain_class(self, analysis: AnalysisResult) -> List[str]:
        """클래스 다이어그램 설명"""
        parts = []
        
        # 클래스 정보
        classes = [e for e in analysis.elements if e.type in ["class", "interface"]]
        if classes:
            class_names = [f'"{cls.name}"' for cls in classes]
            parts.append(f"주요 클래스는 {', '.join(class_names)}입니다.")
        
        # 관계 정보
        inheritance_rels = [r for r in analysis.relationships if "inheritance" in r.type]
        if inheritance_rels:
            parts.append("상속 관계:")
            for rel in inheritance_rels:
                parts.append(f"- {rel.source}는 {rel.target}를 상속합니다.")
        
        return parts

    def _explain_usecase(self, analysis: AnalysisResult) -> List[str]:
        """유스케이스 다이어그램 설명"""
        parts = []
        
        actors = [e for e in analysis.elements if e.type == "actor"]
        usecases = [e for e in analysis.elements if e.type == "usecase"]
        
        if actors:
            actor_names = [f'"{actor.name}"' for actor in actors]
            parts.append(f"시스템 사용자는 {', '.join(actor_names)}입니다.")
        
        if usecases:
            usecase_names = [f'"{uc.name}"' for uc in usecases]
            parts.append(f"제공되는 기능은 {', '.join(usecase_names)}입니다.")
        
        return parts


class PlantUMLQualityAnalyzer:
    """PlantUML 코드 품질 분석 및 개선 제안"""
    
    def analyze_quality(self, analysis: AnalysisResult, plantuml_code: str) -> Tuple[List[Dict], List[Dict]]:
        """코드 품질 분석 및 이슈/제안 생성"""
        issues = []
        suggestions = []
        
        # 기본 구조 검사
        if not plantuml_code.strip().startswith("@startuml"):
            issues.append({
                "type": "syntax",
                "severity": "error",
                "message": "@startuml로 시작하지 않습니다.",
                "line": 1
            })
        
        if not plantuml_code.strip().endswith("@enduml"):
            issues.append({
                "type": "syntax",
                "severity": "error", 
                "message": "@enduml로 끝나지 않습니다.",
                "line": len(plantuml_code.split('\n'))
            })
        
        # 제목 권장
        if not analysis.title:
            suggestions.append({
                "type": "structure",
                "priority": "medium",
                "message": "다이어그램에 제목을 추가하는 것을 권장합니다.",
                "example": "title 다이어그램 제목"
            })
        
        # 복잡도 검사
        complexity = analysis.metadata.get("complexity_score", 0)
        if complexity > 15:
            suggestions.append({
                "type": "complexity",
                "priority": "high",
                "message": "다이어그램이 너무 복잡합니다. 여러 개로 나누는 것을 고려해보세요.",
                "example": "큰 다이어그램을 논리적 단위로 분할"
            })
        
        # 네이밍 검사
        element_names = [e.name for e in analysis.elements]
        for name in element_names:
            if len(name) < 2:
                suggestions.append({
                    "type": "naming",
                    "priority": "low",
                    "message": f"'{name}' 요소의 이름이 너무 짧습니다.",
                    "example": "더 설명적인 이름 사용"
                })
        
        return issues, suggestions


class PlantUMLAnalyzer:
    """PlantUML 코드 종합 분석기"""
    
    def __init__(self):
        self.parser = PlantUMLParser()
        self.explainer = PlantUMLExplainer()
        self.quality_analyzer = PlantUMLQualityAnalyzer()
    
    def analyze(self, plantuml_code: str) -> Dict[str, Any]:
        """PlantUML 코드 종합 분석"""
        try:
            logger.info("🔍 PlantUML 코드 종합 분석 시작...")
            
            # 1. 코드 파싱
            analysis = self.parser.parse(plantuml_code)
            
            # 2. 자연어 설명 생성
            explanation = self.explainer.generate_explanation(analysis)
            
            # 3. 품질 분석
            issues, suggestions = self.quality_analyzer.analyze_quality(analysis, plantuml_code)
            analysis.issues = issues
            analysis.suggestions = suggestions
            
            result = {
                "success": True,
                "diagram_type": analysis.diagram_type.value,
                "title": analysis.title,
                "explanation": explanation,
                "elements_count": len(analysis.elements),
                "relationships_count": len(analysis.relationships),
                "elements": [
                    {
                        "type": e.type,
                        "name": e.name,
                        "line": e.line_number
                    }
                    for e in analysis.elements
                ],
                "relationships": [
                    {
                        "type": r.type,
                        "source": r.source,
                        "target": r.target,
                        "label": r.label
                    }
                    for r in analysis.relationships
                ],
                "metadata": analysis.metadata,
                "quality": {
                    "issues": issues,
                    "suggestions": suggestions,
                    "score": self._calculate_quality_score(issues, suggestions)
                },
                "quality_score": self._calculate_quality_score(issues, suggestions)
            }
            
            logger.info(f"✅ 분석 완료: {len(analysis.elements)}개 요소, {len(issues)}개 이슈")
            return result
            
        except Exception as e:
            logger.error(f"❌ 분석 실패: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "explanation": "코드 분석 중 오류가 발생했습니다."
            }
    
    def _calculate_quality_score(self, issues: List[Dict], suggestions: List[Dict]) -> float:
        """품질 점수 계산 (0-100)"""
        base_score = 100.0
        
        # 이슈에 따른 점수 차감
        for issue in issues:
            if issue["severity"] == "error":
                base_score -= 20
            elif issue["severity"] == "warning":
                base_score -= 10
        
        # 제안에 따른 점수 차감
        for suggestion in suggestions:
            if suggestion["priority"] == "high":
                base_score -= 15
            elif suggestion["priority"] == "medium":
                base_score -= 10
            elif suggestion["priority"] == "low":
                base_score -= 5
        
        return max(0.0, round(base_score, 1))
