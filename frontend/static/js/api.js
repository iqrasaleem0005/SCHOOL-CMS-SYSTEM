class APIError extends Error {
  constructor(message, errors, status) {
    super(message);
    this.errors = errors;
    this.status = status;
  }
}

const API = {
  async request(method, endpoint, body = null) {
    const config = {
      method,
      headers: { 'Content-Type': 'application/json' },
    };
    if (body) config.body = JSON.stringify(body);

    try {
      const response = await fetch(`/api${endpoint}`, config);
      const data = await response.json();
      if (!data.success) throw new APIError(data.message, data.errors, response.status);
      return data.data;
    } catch (err) {
      if (err instanceof APIError) throw err;
      throw new APIError('Network error — please check the application is running', [], 0);
    }
  },
  get: (endpoint) => API.request('GET', endpoint),
  post: (endpoint, body) => API.request('POST', endpoint, body),
  put: (endpoint, body) => API.request('PUT', endpoint, body),
  delete: (endpoint) => API.request('DELETE', endpoint),
};
