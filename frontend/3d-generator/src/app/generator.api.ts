import { HttpClient, HttpErrorResponse, HttpParams } from '@angular/common/http';
import { inject, Injectable } from '@angular/core';
import { firstValueFrom } from 'rxjs';
import { LabelFields, Widths } from './label-layout';

export interface Label extends LabelFields { id: string; plate: string; letters: string; modified: string }
export interface Info { widths: Widths; folder: string; missing: string[] }

/** The generator's own API (GENERATOR/api.py, port 8101). */
@Injectable({ providedIn: 'root' })
export class GeneratorApi {
  private readonly http = inject(HttpClient);

  info() { return firstValueFrom(this.http.get<Info>('/api/generator/info')); }
  font() { return firstValueFrom(this.http.get('/api/generator/font', { responseType: 'arraybuffer' })); }
  labels() { return firstValueFrom(this.http.get<Label[]>('/api/generator/labels')); }
  save(fields: LabelFields, overwrite: boolean) { return firstValueFrom(this.http.post<Label>('/api/generator/labels', { ...fields, overwrite })); }
  remove(id: string, force: boolean) { return firstValueFrom(this.http.delete<void>(`/api/generator/labels/${encodeURIComponent(id)}`, { params: { force } })); }
  projectUrl(ids: string[]) { return '/api/generator/labels.3mf?' + ids.reduce((p, id) => p.append('id', id), new HttpParams()).toString(); }
}

export function errorText(error: unknown): string {
  if (error instanceof HttpErrorResponse) {
    const detail = (error.error as { detail?: unknown } | null)?.detail;
    if (typeof detail === 'string') return detail;
    if (error.status === 0 || error.status >= 500) return 'The generator API does not answer: start it with "npm run api"';
    return error.message;
  }
  return String(error);
}
