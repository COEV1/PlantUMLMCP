/**
 * 템플릿 API 클라이언트
 * 백엔드 템플릿 API와 통신하는 클라이언트 모듈
 */

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

class TemplateAPI {
  constructor() {
    this.baseURL = `${API_BASE_URL}/api/templates`;
  }

  /**
   * HTTP 요청을 보내는 헬퍼 메서드
   */
  async request(endpoint, options = {}) {
    const url = `${this.baseURL}${endpoint}`;
    const config = {
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
      ...options,
    };

    try {
      const response = await fetch(url, config);
      
      if (!response.ok) {
        throw new Error(`HTTP ${response.status}: ${response.statusText}`);
      }

      return await response.json();
    } catch (error) {
      console.error('Template API request failed:', error);
      throw error;
    }
  }

  /**
   * 템플릿 검색 및 목록 조회
   */
  async searchTemplates(params = {}) {
    const searchParams = new URLSearchParams();
    
    // 검색 파라미터 구성
    if (params.query) searchParams.append('query', params.query);
    if (params.diagram_type) searchParams.append('diagram_type', params.diagram_type);
    if (params.category) searchParams.append('category', params.category);
    if (params.complexity) searchParams.append('complexity', params.complexity);
    if (params.tags && params.tags.length > 0) {
      searchParams.append('tags', params.tags.join(','));
    }
    if (params.author) searchParams.append('author', params.author);
    if (params.is_featured !== undefined) {
      searchParams.append('is_featured', params.is_featured);
    }
    if (params.sort_by) searchParams.append('sort_by', params.sort_by);
    if (params.sort_order) searchParams.append('sort_order', params.sort_order);
    if (params.limit) searchParams.append('limit', params.limit);
    if (params.offset) searchParams.append('offset', params.offset);

    const queryString = searchParams.toString();
    const endpoint = queryString ? `/?${queryString}` : '/';
    
    return await this.request(endpoint);
  }

  /**
   * 특정 템플릿 조회
   */
  async getTemplate(templateId) {
    return await this.request(`/${templateId}`);
  }

  /**
   * 새 템플릿 생성
   */
  async createTemplate(templateData) {
    return await this.request('/', {
      method: 'POST',
      body: JSON.stringify(templateData),
    });
  }

  /**
   * 템플릿 통계 정보 조회
   */
  async getTemplateStats() {
    return await this.request('/stats/overview');
  }

  /**
   * 추천 템플릿 조회
   */
  async getFeaturedTemplates(limit = 10) {
    return await this.searchTemplates({
      is_featured: true,
      sort_by: 'rating',
      sort_order: 'desc',
      limit
    });
  }

  /**
   * 인기 템플릿 조회
   */
  async getPopularTemplates(limit = 10) {
    return await this.searchTemplates({
      sort_by: 'usage_count',
      sort_order: 'desc',
      limit
    });
  }

  /**
   * 카테고리별 템플릿 조회
   */
  async getTemplatesByCategory(category, limit = 20) {
    return await this.searchTemplates({
      category,
      sort_by: 'rating',
      sort_order: 'desc',
      limit
    });
  }

  /**
   * 다이어그램 타입별 템플릿 조회
   */
  async getTemplatesByType(diagramType, limit = 20) {
    return await this.searchTemplates({
      diagram_type: diagramType,
      sort_by: 'usage_count',
      sort_order: 'desc',
      limit
    });
  }

  /**
   * 사용자 정의 템플릿 관련 메서드들
   */

  /**
   * 사용자 템플릿 목록 조회
   */
  async getUserTemplates(params = {}) {
    return await this.searchTemplates({
      ...params,
      author: 'user', // 사용자 템플릿만 필터링
      sort_by: params.sort_by || 'created_at',
      sort_order: params.sort_order || 'desc'
    });
  }

  /**
   * 템플릿 업데이트
   */
  async updateTemplate(templateId, updateData) {
    return await this.request(`/${templateId}`, {
      method: 'PUT',
      body: JSON.stringify(updateData),
    });
  }

  /**
   * 템플릿 삭제
   */
  async deleteTemplate(templateId) {
    return await this.request(`/${templateId}`, {
      method: 'DELETE',
    });
  }

  /**
   * 현재 코드에서 템플릿 생성 (메타데이터 자동 추출)
   */
  async createTemplateFromCode(plantUMLCode, metadata = {}) {
    // PlantUML 코드에서 메타데이터 자동 추출
    const extractedMetadata = this.extractMetadataFromCode(plantUMLCode);
    
    const templateData = {
      title: metadata.title || extractedMetadata.title || `사용자 템플릿 ${new Date().toLocaleDateString()}`,
      description: metadata.description || extractedMetadata.description || '사용자가 생성한 템플릿',
      diagram_type: metadata.diagram_type || extractedMetadata.diagram_type || 'sequence',
      category: metadata.category || 'general',
      complexity: metadata.complexity || 'intermediate',
      plantuml_code: plantUMLCode,
      tags: metadata.tags || extractedMetadata.tags || [],
      author: 'user',
      is_public: metadata.is_public || false,
      variables: metadata.variables || {},
      instructions: metadata.instructions || ''
    };

    return await this.createTemplate(templateData);
  }

  /**
   * PlantUML 코드에서 메타데이터 자동 추출
   */
  extractMetadataFromCode(plantUMLCode) {
    const metadata = {
      title: '',
      description: '',
      diagram_type: 'sequence',
      tags: []
    };

    // 제목 추출 (title 키워드)
    const titleMatch = plantUMLCode.match(/title\s+(.+)/i);
    if (titleMatch) {
      metadata.title = titleMatch[1].trim();
    }

    // 다이어그램 타입 자동 감지
    const codeContent = plantUMLCode.toLowerCase();
    if (codeContent.includes('participant') || codeContent.includes('actor') || codeContent.includes('->')) {
      metadata.diagram_type = 'sequence';
      metadata.tags.push('sequence', 'interaction');
    } else if (codeContent.includes('class') || codeContent.includes('interface')) {
      metadata.diagram_type = 'class';
      metadata.tags.push('class', 'oop');
    } else if (codeContent.includes('usecase') || codeContent.includes('(')) {
      metadata.diagram_type = 'usecase';
      metadata.tags.push('usecase', 'requirements');
    } else if (codeContent.includes('start') || codeContent.includes('stop') || codeContent.includes('if')) {
      metadata.diagram_type = 'activity';
      metadata.tags.push('activity', 'process');
    } else if (codeContent.includes('component') || codeContent.includes('package')) {
      metadata.diagram_type = 'component';
      metadata.tags.push('component', 'architecture');
    }

    // 복잡도 추정 (코드 라인 수 기반)
    const lineCount = plantUMLCode.split('\n').filter(line => line.trim().length > 0).length;
    if (lineCount <= 10) {
      metadata.complexity = 'beginner';
      metadata.tags.push('simple');
    } else if (lineCount <= 25) {
      metadata.complexity = 'intermediate';
    } else if (lineCount <= 50) {
      metadata.complexity = 'advanced';
      metadata.tags.push('detailed');
    } else {
      metadata.complexity = 'expert';
      metadata.tags.push('complex');
    }

    // 사용자 태그 추가
    metadata.tags.push('user_created', 'custom');

    return metadata;
  }

  /**
   * 템플릿 복제 (기존 템플릿 기반으로 새 템플릿 생성)
   */
  async duplicateTemplate(templateId, newMetadata = {}) {
    const originalTemplate = await this.getTemplate(templateId);
    if (!originalTemplate.success) {
      throw new Error('원본 템플릿을 찾을 수 없습니다.');
    }

    const template = originalTemplate.template;
    const duplicatedData = {
      title: newMetadata.title || `${template.title} (복사본)`,
      description: newMetadata.description || template.description,
      diagram_type: template.diagram_type,
      category: newMetadata.category || template.category,
      complexity: newMetadata.complexity || template.complexity,
      plantuml_code: template.plantuml_code,
      tags: [...(template.tags || []), 'duplicated', 'user_created'],
      author: 'user',
      is_public: false,
      variables: template.variables || {},
      instructions: newMetadata.instructions || template.instructions || ''
    };

    return await this.createTemplate(duplicatedData);
  }
}

// 싱글톤 인스턴스 생성
export const templateAPI = new TemplateAPI();
export default templateAPI;
