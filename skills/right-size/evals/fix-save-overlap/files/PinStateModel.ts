import {pinService} from './PinService';

/**
 * Holds the user's pinned rows and writes them to the server.
 *
 * Bug report: a user pins two rows in quick succession. Sometimes the second
 * pin is gone after the next refresh. The two save requests overlap, and the
 * server can apply the first one last.
 */
export class PinStateModel {
    pins: string[] = [];

    togglePin(id: string) {
        this.pins = this.pins.includes(id)
            ? this.pins.filter(it => it !== id)
            : [...this.pins, id];
        this.saveAsync();
    }

    async saveAsync() {
        await pinService.savePins(this.pins);
    }

    // Called by the app-wide refresh timer every 30 seconds, and on demand.
    async refreshAsync() {
        const pins = await pinService.loadPins();
        this.pins = pins;
    }
}
