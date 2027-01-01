import { DestroyRef, inject, Injectable, signal } from '@angular/core';
import { SwUpdate } from '@angular/service-worker';
import { APP_VERSION } from './version';

/** Is `found` a later X.Y.Z than `running`? */
export function isNewer(found: string, running: string): boolean {
  const a = found.split('.').map(Number), b = running.split('.').map(Number);
  const first = a.findIndex((n, i) => n !== b[i]);
  return first >= 0 && a[first] > (b[first] ?? 0);
}

/** Learns of a new build the moment the API sees one (server-sent events), for the badge in the toolbar and on the Dock icon. */
@Injectable({ providedIn: 'root' })
export class NewVersion {
  private readonly updates = inject(SwUpdate);
  /** The version that is waiting ('' when only the build changed), or null: this one is the latest. */
  readonly waiting = signal<string | null>(null);

  constructor() {
    if (this.updates.isEnabled) {
      this.updates.versionUpdates.subscribe(event => {
        if (event.type === 'VERSION_READY') this.show((event.latestVersion.appData as { version?: string } | undefined)?.version ?? '');
      });
    }
    // ngsw-bypass: the service worker must leave this endless request alone. EventSource reconnects by itself.
    const events = new EventSource('/api/generator/events?ngsw-bypass');
    events.addEventListener('build', event => {
      const { version } = JSON.parse((event as MessageEvent<string>).data) as { version: string };
      if (this.updates.isEnabled) void this.updates.checkForUpdate().catch(() => false); // downloads it: then VERSION_READY
      else if (isNewer(version, APP_VERSION)) this.show(version);
    });
    inject(DestroyRef).onDestroy(() => events.close());
  }

  private show(version: string) {
    this.waiting.set(version);
    void (navigator as Navigator & { setAppBadge?: () => Promise<void> }).setAppBadge?.().catch(() => undefined);
  }

  async apply() {
    void (navigator as Navigator & { clearAppBadge?: () => Promise<void> }).clearAppBadge?.().catch(() => undefined);
    try { if (this.updates.isEnabled) await this.updates.activateUpdate(); } catch { /* reload anyway */ }
    location.reload();
  }
}
