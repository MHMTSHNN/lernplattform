import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../environments/environment';

@Injectable({ providedIn: 'root' })
export class ProgressService {
  private api = environment.apiUrl;

  constructor(private http: HttpClient) {}

  completeLesson(lessonId: number) {
    return this.http.post(`${this.api}/progress/lessons/${lessonId}/complete/`, {});
  }

  getCourseProgress(slug: string) {
    return this.http.get<any>(`${this.api}/progress/courses/${slug}/`);
  }
}
