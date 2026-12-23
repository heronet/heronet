# Siratul Islam

I maintain sensor drivers in the **Linux kernel** and the **Biometrics and Authentication subsystems in Zephyr RTOS**, including FIDO2. I study physics at Shahjalal University of Science and Technology in Sylhet, Bangladesh.

## Linux kernel

I wrote and maintain two drivers in [Industrial I/O (IIO)](https://github.com/torvalds/linux/tree/master/drivers/iio) and review patches on the [linux-iio mailing list](https://lore.kernel.org/linux-iio/?q=f%3Asiratul.islam%40linux.dev).

| Device | What it measures | Driver |
| --- | --- | --- |
| STMicroelectronics VL53L1X | Distance using time of flight | [vl53l1x-i2c.c](https://github.com/torvalds/linux/blob/master/drivers/iio/proximity/vl53l1x-i2c.c) |
| QST QMC5883L | Magnetic field along three axes | [qmc5883l.c](https://github.com/torvalds/linux/blob/master/drivers/iio/magnetometer/qmc5883l.c) |

<!-- mainline:start -->
### Linux contributions

| Activity | Count | Latest activity |
| --- | ---: | --- |
| [Mainline commits authored](https://github.com/torvalds/linux/commits/master/?author=heronet) | **8** | [`76fde0f9eacc`](https://github.com/torvalds/linux/commit/76fde0f9eacce64938f669d1bcafbef1e4b54417) |
| Mainline commits with my Reviewed-by | **5** | [`309bd0104163`](https://github.com/torvalds/linux/commit/309bd01041636b587bcb424b243640b448bd62f7) |
| [Patches reviewed](https://www.sirat.me/#reviews) | **21** | [Thread](https://lore.kernel.org/all/179810890284.2769.16108000460076446546.b4-review%40b4/) |
| [Mailing-list threads participated in](https://www.sirat.me/#reviews) | **49** | [Thread](https://lore.kernel.org/all/179810890284.2769.16108000460076446546.b4-review%40b4/) |

<sub>Series reviews cover all patches in that revision. Threads include reviews and discussions. Mainline credits are counted separately in torvalds/linux.</sub>
<!-- mainline:end -->

## Zephyr RTOS

I maintain [Biometrics Drivers, Authentication and FIDO2](https://github.com/zephyrproject-rtos/zephyr/blob/main/MAINTAINERS.yml). I designed the [biometric driver API](https://github.com/zephyrproject-rtos/zephyr/pull/100139) and built a [CTAP 2.1 authenticator](https://github.com/zephyrproject-rtos/zephyr/tree/main/subsys/authentication/fido2) for microcontrollers. My research explores how industrial devices can authenticate maintenance requests while meeting real-time deadlines.

### Drivers I wrote

| Hardware | What I added | Upstream |
| --- | --- | --- |
| GT-5X and ZFM-x0 | Two fingerprint drivers, a shell interface and an emulator for testing | [#100139](https://github.com/zephyrproject-rtos/zephyr/pull/100139) |
| HUB12 | LED matrix driver with horizontal panel chaining | [#97921](https://github.com/zephyrproject-rtos/zephyr/pull/97921) · [#98445](https://github.com/zephyrproject-rtos/zephyr/pull/98445) |
| TM1637 | Seven-segment display driver | [#96510](https://github.com/zephyrproject-rtos/zephyr/pull/96510) |

<details>
<summary>Nine board ports across Arm, Xtensa and RISC-V</summary>

- WeAct STM32 [F446](https://github.com/zephyrproject-rtos/zephyr/pull/91886), [WB55](https://github.com/zephyrproject-rtos/zephyr/pull/97435) and [G030](https://github.com/zephyrproject-rtos/zephyr/pull/97553) Core boards
- WeAct [ESP32-S3-B](https://github.com/zephyrproject-rtos/zephyr/pull/96687), [ESP32-S3 Mini](https://github.com/zephyrproject-rtos/zephyr/pull/97720), [ESP32-C3 Mini](https://github.com/zephyrproject-rtos/zephyr/pull/97670) and [ESP32-C6 Mini](https://github.com/zephyrproject-rtos/zephyr/pull/97578)
- [DOIT ESP32 DevKit V1](https://github.com/zephyrproject-rtos/zephyr/pull/97882) and [WEMOS LOLIN32 Lite](https://github.com/zephyrproject-rtos/zephyr/pull/100080)

</details>

<!-- zephyr:start -->
| Zephyr activity | Count |
| --- | ---: |
| [Commits authored on main](https://github.com/zephyrproject-rtos/zephyr/commits/main/?author=heronet) | **64** |
| [Merged pull requests](https://github.com/zephyrproject-rtos/zephyr/pulls?q=is%3Apr+author%3Aheronet+is%3Amerged) | **26** |
| [PRs with a review decision](https://www.sirat.me/#zephyr-reviews) | **19** |
<!-- zephyr:end -->
