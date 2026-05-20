import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../environments/environment';

@Injectable({ providedIn: 'root' })
export class CoursesService {
  private api = environment.apiUrl;

  constructor(private http: HttpClient) {}

  getCourses(params?: any) {
    return this.http.get<any>(`${this.api}/courses/`, { params });
  }

  getCourse(slug: string) {
    return this.http.get<any>(`${this.api}/courses/${slug}/`);
  }

  getCategories() {
    return this.http.get<any[]>(`${this.api}/courses/categories/`);
  }

  enroll(slug: string) {
    return this.http.post(`${this.api}/courses/${slug}/enroll/`, {});
  }

  getMyEnrollments() {
    return this.http.get<any[]>(`${this.api}/courses/my-enrollments/`);
  }
  createCourse(data: any) {
  return this.http.post(`${this.api}/courses/`, data);
}
}
