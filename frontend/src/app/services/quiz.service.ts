import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../environments/environment';

@Injectable({ providedIn: 'root' })
export class QuizService {
  private api = environment.apiUrl;

  constructor(private http: HttpClient) {}

  getQuiz(id: number) {
    return this.http.get<any>(`${this.api}/quizzes/${id}/`);
  }

  submitQuiz(id: number, answers: {question: number, choice: number}[]) {
    return this.http.post<any>(`${this.api}/quizzes/${id}/submit/`, { answers });
  }

  getMyAttempts() {
    return this.http.get<any[]>(`${this.api}/quizzes/my-attempts/`);
  }
}
