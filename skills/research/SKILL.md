---
name: research
description: Research Android Arduino IDE architecture, Android-native toolchains, USB serial access, upstream repositories, and compile/upload pipeline references for AP-IDE. Use before making architecture or toolchain decisions.
---

# AP-IDE Architecture Research & Reference Guide

## How to use this research

Use this as an engineering reference when working on `AirysDark/AP-IDE`. Treat the technical notes and commands below as research hypotheses/reference examples, not proof that the current app implements them. Before relying on a claim, inspect current Android SDK behavior, upstream source, supported board/core versions, and AP-IDE's actual implementation. Keep the product multi-board and architecture-driven.

## 1. Core architectural realities on Android

### Android sandbox and executable-file restrictions (Android 10+, API 29+)

- Android restricts execution of binaries stored in writable application data directories and shared storage. Do not assume a compiler executable can be unpacked to `context.filesDir` or `/sdcard` and executed.
- Candidate approaches include packaging compatible native executables/libraries in the APK's native-library area (for example, `app/src/main/jniLibs/arm64-v8a/`) so they are installed under `applicationInfo.nativeLibraryDir`, or invoking native code through JNI.
- Validate the exact Android version, target SDK, linker behavior, executable permissions, packaging configuration, and dynamic dependencies. A file ending in `.so` is not automatically a compatible executable, and JNI does not make a desktop binary Android-compatible.

### Glibc versus Bionic

- Official Arduino package indexes often distribute desktop Linux toolchains linked against glibc and a loader such as `/lib/ld-linux-aarch64.so.1`; those binaries generally cannot run directly under Android's Bionic environment.
- Prefer toolchains built for Android/Bionic using the Android NDK, or evaluate Android-native builds such as Termux packages. Verify every executable's ABI, interpreter, shared-library dependencies, licensing, relocatability, and runtime environment.
- Do not assume setting `LD_LIBRARY_PATH` alone resolves ABI or libc incompatibilities.

### USB OTG serial access

- Ordinary unrooted Android apps should use Android USB Host APIs rather than assuming they can open Linux serial device nodes such as `/dev/ttyUSB0`.
- Use `android.hardware.usb.UsbDeviceConnection` and a serial-driver layer for USB transfers. USB permission requests and device lifecycle handling are required.
- USB-to-UART adapters commonly expose DTR/RTS controls; toggling them may reset a connected Arduino into its bootloader, depending on board circuitry and adapter behavior.

### Hybrid upload strategy

- Native `avrdude` commonly expects a POSIX serial interface. A normal Android app may not have a directly accessible tty device, so a direct Android USB Host implementation can be simpler than adding a PTY/socket bridge.
- Consider implementing supported upload protocols over the Android serial-port abstraction (for example, STK500v1 for compatible AVR bootloaders) while retaining native uploader support where its execution and transport requirements are satisfied.
- Do not assume one protocol fits all boards. Protocol, baud rate, reset behavior, packet framing, memory layout, and bootloader support must come from each platform/board configuration.

## 2. Essential upstream and reference repositories

These repositories are references to inspect; they are not endorsements of copying code without reviewing licenses and version compatibility.

### A. USB-to-serial communication on Android

- **mik3y/usb-serial-for-android** — https://github.com/mik3y/usb-serial-for-android
  - Android USB Host serial library.
  - Drivers include common adapters such as CH340/CH341, FTDI, CP210x, Prolific PL2303, and CDC/ACM (confirm support against the version selected).
  - Provides serial-port control operations such as DTR/RTS where supported; useful for Arduino auto-reset.

### B. Official Arduino cores, specifications, and build recipes

- **arduino/ArduinoCore-avr** — https://github.com/arduino/ArduinoCore-avr
  - Official AVR core; inspect `cores/arduino`, `variants/standard`, `boards.txt`, and `platform.txt` for build recipes and board properties.
- **espressif/arduino-esp32** — https://github.com/espressif/arduino-esp32
  - Official ESP32 Arduino core; inspect board definitions, partition tables, and platform build recipes for ESP32 support.
- **arduino/arduino-cli** — https://github.com/arduino/arduino-cli
  - Reference for package-index parsing, library dependency resolution, board/platform configuration, and sketch preprocessing/build orchestration.
- **arduino/arduino-builder** — https://github.com/arduino/arduino-builder
  - Historical reference for sketch preprocessing, tab concatenation, and generated function prototypes. Check maintenance status and current CLI behavior before adopting details.

### C. Android-compatible toolchains and build scripts

- **termux/termux-packages** — https://github.com/termux/termux-packages
  - Build recipes and patches for Android-native packages, including LLVM/Clang, LLD, AVR-related tools, and upload utilities where available.
  - Inspect current package recipes and dependencies rather than assuming every named package is currently provided.
- **arduino/toolchain-avr** — https://github.com/arduino/toolchain-avr
  - Reference build scripts and patches for AVR-GCC, AVR Binutils, and AVR Libc.
  - Useful as source material when evaluating whether a custom Android-compatible toolchain can be built; upstream desktop artifacts are not automatically Bionic-compatible.

### D. Firmware uploaders and bootloader protocols

- **avrdudes/avrdude** — https://github.com/avrdudes/avrdude
  - Reference implementation for AVR programming protocols, including STK500 variants and AVR109; inspect the current source and configuration for exact behavior.
- **Optiboot/optiboot** — https://github.com/Optiboot/optiboot
  - Bootloader source for common ATmega328P boards. Useful for validating compatible STK500v1 behavior and flash page details; verify values for the exact bootloader and target.
- **espressif/esptool** — https://github.com/espressif/esptool
  - Reference implementation for ESP-family ROM bootloader communication, including serial framing and flashing workflows; protocol details vary by chip generation.
- **physicaloid/PhysicaloidLibrary** — https://github.com/physicaloid/PhysicaloidLibrary
  - Legacy Android USB Host serial/upload reference. Review maintenance, compatibility, and license before reuse.
- **Bluino/BluinoLoader** — https://github.com/Bluino/BluinoLoader
  - Legacy Android Arduino IDE/uploader reference for UI and toolchain packaging concepts. Verify repository activity and license.

## 3. Step-by-step compile and upload pipeline reference

This is a reference pipeline, not a universal recipe. Derive flags and commands from the selected core's `platform.txt`, board properties, tool versions, and target architecture. Do not hard-code UNO-specific assumptions into the multi-board architecture.

### 1. Preprocess `.ino` tabs

- Concatenate tabs with the primary sketch first, according to Arduino sketch rules.
- Handle UTF-8 BOMs and inject `#include <Arduino.h>` when appropriate.
- Generate forward declarations for top-level functions using behavior compatible with the selected Arduino preprocessing implementation.
- Save the generated source (often `sketch.cpp`) and preserve diagnostics/source mapping where possible.

### 2. Compile core and sketch

Example AVR compile command for an ATmega328P/UNO-style target (illustrative only; actual flags and include paths must come from the selected platform recipe):

```sh
avr-g++ -c -g -Os -w -std=gnu++11 \
  -ffunction-sections -fdata-sections \
  -mmcu=atmega328p -DF_CPU=16000000L \
  -DARDUINO=10819 -DARDUINO_AVR_UNO -DARDUINO_ARCH_AVR \
  -I<core> -I<variant> <input.cpp> -o <output.o>
```

The command name and flags above assume an AVR toolchain; other architectures require their own platform recipes and tools.

### 3. Archive core objects

Illustrative AVR archive step:

```sh
avr-ar rcs core.a wiring.c.o wiring_digital.c.o HardwareSerial.cpp.o main.cpp.o
```

Use the actual object list produced by the selected core's recipe. This is not a complete or universal list.

### 4. Link ELF

Illustrative AVR link step:

```sh
avr-gcc -w -Os -g -flto -fuse-linker-plugin \
  -Wl,--gc-sections -mmcu=atmega328p \
  -o sketch.elf sketch.cpp.o core.a -lm
```

Use the toolchain's supported LTO/linker options and the selected board's link recipe.

### 5. Generate Intel HEX

Illustrative AVR command:

```sh
avr-objcopy -O ihex -R .eeprom sketch.elf sketch.hex
```

Confirm the output format and memory regions for the selected target.

### 6. Upload over Android USB serial

For a compatible STK500v1 bootloader, the broad workflow is:

1. Open the granted USB serial connection with the board-configured baud rate and serial format. Common AVR settings include 115200 baud for some Uno/new Nano bootloaders and 57600 baud for some older Nano bootloaders; these are examples, not universal defaults.
2. Apply the board/adapter-appropriate DTR/RTS reset sequence and timing. Verify against the hardware and serial-driver behavior.
3. Synchronize with the bootloader and validate the exact response framing.
4. Parse Intel HEX records, validate checksums and addresses, and translate records into the target's flash/page layout.
5. Send address/load/program commands according to the exact bootloader protocol and page size, checking every response and handling timeouts/retries.
6. Exit programming mode if required and report success only after protocol-level confirmation.

The following byte sequences are examples to investigate against the specific Optiboot/STK500v1 implementation, not a complete implementation or universal protocol specification:

- Sync example: `0x30 0x20`, often expecting an `0x14 0x10` response.
- Load-address and page-program commands depend on protocol framing, word addressing, page size, and target. Do not copy an unverified fixed 128-byte page sequence into a generic uploader.
- End-programming behavior varies by implementation; verify the relevant command and expected response from upstream source.

## 4. Research workflow for AP-IDE changes

1. Identify the exact AP-IDE component and current behavior from source/tests, not documentation alone.
2. Read the relevant upstream documentation/source at the pinned version or commit.
3. Confirm licensing, maintenance status, platform constraints, and dependencies.
4. Separate APK build success from sketch compilation and device upload success.
5. Design architecture around platform metadata and tool recipes, avoiding board-specific assumptions in generic code.
6. Add tests for parsing, command construction, preprocessing, error handling, and protocol framing where applicable.
7. Record source URLs, versions/commits, tested configurations, unresolved assumptions, and the evidence supporting each conclusion.
