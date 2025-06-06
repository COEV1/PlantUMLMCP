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
}

// 싱글톤 인스턴스 생성
export const templateAPI = new TemplateAPI();
export default templateAPI;
