# OpenC3 COSMOS Project

This git repo is used as a starting point for running and configuring OpenC3 COSMOS for your specific project. It includes the necessary scripts to run OpenC3 COSMOS, but does not come with all the source code and relies on running released containers rather than building containers from source. This is the recommended starting place for any project who wants to use OpenC3 COSMOS, but not develop the core system.

## Quick Start

1. git clone https://github.com/openc3/cosmos-project.git cosmos-myprojectname
2. Checkout the version tag you want.
   ```
   git checkout v6.9.1
   ```
3. Start OpenC3 COSMOS
   - On Linux/Mac: ./openc3.sh run
   - On Windows: openc3.bat run
4. After approximately 2 minutes, open a web browser to http://localhost:2900
   - If you run "docker ps", you can watch until the openc3-cosmos-init container completes, at which point the system should be fully configured and ready to use.

## What I done
This setup runs MediaMTX for RTSP rebroadcasting/recording and OpenC3 COSMOS to provide a UI/commands to switch which stream is routed to a stable “live” output.

* **Two input streams** published into MediaMTX:

  * `/cam1`
  * `/cam2`
* One stable output path viewers use:

  * `/live`
* A COSMOS **plugin/target** (`MEDIAMTX`) that sends HTTP API commands to MediaMTX to switch the source feeding `/live`.

## COSMOS Login
* URL: http://localhost:2900
* Password: 12345678

## MediaMTX configuration

MediaMTX exposes:

* RTSP: `8554`
* API: `9997`

Your `mediamtx.yml` enables the API and internal auth (`admin/admin`).


## Watch the “live” output

Viewers always use the stable output:

* RTSP: `rtsp://admin:admin@localhost:8554/live`

* Via Web: http://localhost:8888/live/

## Switching the stream

### A) Switch via MediaMTX API (curl)

Switch `/live` to cam1:

```bash
curl -u admin:admin -X PATCH \
  -H "Content-Type: application/json" \
  -d '{"source":"rtsp://admin:admin@127.0.0.1:8554/cam1"}' \
  http://localhost:9997/v3/config/paths/patch/live
```

Switch `/live` to cam2:

```bash
curl -u admin:admin -X PATCH \
  -H "Content-Type: application/json" \
  -d '{"source":"rtsp://admin:admin@127.0.0.1:8554/cam2"}' \
  http://localhost:9997/v3/config/paths/patch/live
```

### B) Switch via COSMOS

1. Open COSMOS UI (default):

   * `http://localhost:2900`
2. Go to **Command Sender**
3. Target: `MEDIAMTX`
4. Send:

   * `SWITCH_TO_CAM1` or `SWITCH_TO_CAM2`


## Recording

Recording is handled by MediaMTX (configured in `mediamtx.yml`) and written under the recordings volume (e.g. `./recordings/...`). Switches are recorded as they happen in the `/live` stream timeline.