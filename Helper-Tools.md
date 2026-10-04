The operation of MBF is assisted by numerous scripts.

  * [Startup Scripts](#startup-scripts)
  * [GUI Helper Scripts](#gui-helper-scripts)
    * [Tune Fitter](#tune-fitter)
  * [Development Scripts](#development-scripts)



## Startup Scripts
./load_fpga
```text
Usage: load_fpga [-f bit-file] [addresses]
    -f bit-file
        Optionally specify location of bit file, otherwise $BIT_FILE will
        be loaded from the current directory
```
Loads an FPGA image onto the specified AMC card, must be invoked on the target MTCA CPU.

tools/flash_fpga
```text
tools/flash_fpga amc525_lmbf.bit 200
```
Permanently stores FPGA image on the specified AMC525 card.  The last octet of the AMC525 card is specified, and this tool must be run on the MTCA system.  The given image will be automatically loaded as the AMC card boots.  It takes just over 4 minutes to run this command as writing to the flash is slow.

tools/start-iocAn IOC is configured by creating a soft link to this script with the name of the IOC in the iocs directory.

epics/runioc
```text
Usage: runioc [options] config-file
Starts MBF IOC with configured options.
    -v      Run with valgrind memory checker enabled
    -l      Add leak check to valgrind (must specify -v first)
    -t      Add track origins to valgrind (must specify -v first)
    -q      Disable PV logging
    -u      Don't lock hardware registers
    -z      Disable delay compensation
    -n      Run without initialising hardware

```
This is the main launcher for running the EPICS IOC.  Don't use the -v option for normal operation as it slows things down too much.  The -z option is only for use with delay compensation measurement.  The -n option is only useful for demonstration or simple IOC debugging.

This script should not normally be run directly, instead use the launcher links in iocs.

epics/setup_mbf
```text
setup_mbf ioc-config
```
This script is run as part of IOC initialisation to initialise the hardware.  The main work is programming the three devices (PLL, ADC, DAC) on the FMC500 card.  An IOC configuration file must be passed as the only argument.

epics/initial-state
```text
initial-state ioc-name
```
This helper script can be run after the first run of an EPICS IOC or when the state file has been deleted.  The compensation filters and ADC limits are reset, the bunch output gains are all set to 1, and some initial bank configurations are set.

epics/runopiThis script launches an EDM panel with access to the available MBF systems.


## GUI Helper Scripts
All of the scripts described here are run as helpers for the EDM screens.

epics/opi/scripts/mbf-run-commandThis is a wrapper script for running other helper scripts in a temporary xterm terminal.  This is done so that if the script fails then the output can be reviewed.

epics/opi/scripts/mbf-helpThis script launches Firefox to view the appropriate help page when the help button ![](images/storage/help.png) on a GUI screen is pressed.

sites/DLS/scripts/mbf-setup-tuneThis script is Diamond specific, and is called in response to each of the "Tune" setup buttons at the bottom of the [[MBF Overview|MBF-Overview]] page (as configured at Diamond).


```text
usage: mbf-setup-tune [-h] [-c CONFIG] [-d] [-m RING_MODE] [-t TUNE] [-n]
                      device mode

Configure device in specified setup mode.

positional arguments:
  device        TMBF device name to configure
  mode          Configuration mode, must be one of TUNE, AP, FB

optional arguments:
  -h, --help    show this help message and exit
  -c CONFIG     Alternative configuration file
  -d            Enable debug mode
  -m RING_MODE  Specify ring mode, otherwise PV will be consulted
  -t TUNE       Specify tune, otherwise config file will be consulted
  -n            Dry run, don't actually write to device
```
The configuration mode is set according to the button name as follows:



| Tune setup | Mode | Description | 
|  --- |  --- |  --- | 
| Tune Only | TUNE | Normal tune measurement configuration without feedback. | 
| Tune Special | AP | Special configuration for accelerator physics.  Wider tune measurement sweep. | 
| Feedback On & Tune | FP | Normal tune measurement together with bunch-by-bunch feedback. | 

The setup is read from two files:



| File | Description | 
|  --- |  --- | 
| setup_defaults.py | This sets defaults for all of the settings that will be written by this script. | 
| MBF_tune.config | This file is designed to be edited by operators and is used to fine tune the behaviour of this script. | 


### Tune Fitter
The tune fitter is managed by the following scripts.

tune_fit/runiocScript for launching the tune fitter.

iocs/start-fitterHelper script for launching tune fitter IOC.

tune_fit/plot_replayUsed to run tune fitter algorithm on canned data.


## Development Scripts
Note that build scripts are not documented here.

epics/measure/measure_delaysThis script should be run when changes have been made to the firmware.  An IOC must be started in TMBF mode with the -z flag and then this script is launched with the name of the IOC passed as the only argument.  The output from this script is then used to update the file epics/hardware_delays.

tools/reg
```text
usage: reg [-h] [-a ADDR] bank [reg] [value]

Read/write raw registers

positional arguments:
  bank        Register bank to access according to mapping: 0 SYS - System
              control registers; 1 CTRL - Shared DSP management registers; 2
              DSP0 - First DSP channel control; 3 DSP1 - Second DSP channel
              control
  reg         Register to read or write. If not specified, entire bank is read
  value       Value to write to register if specifed

optional arguments:
  -h, --help  show this help message and exit
  -a ADDR     Set physical address of card. If not specified then card 0
```
Provides direct access to FPGA registers by register number.  Use with care!

tools/spi
```
tools/spi spi reg [value]] ]></ac:plain-text-body></ac:structured-macro><p>Provides direct access to the FMC 500 SPI registers.  Use with care!  If no value is given the register is read, otherwise <code>value</code> is written to the register.  The <code>spi</code> parameter determines which device is addressed:</p><table class="wrapped"><colgroup><col /><col /><col /></colgroup><tbody><tr><th><code>spi</code></th><th>Device</th><th>Description</th></tr><tr><td>0</td><td>LMK04828B</td><td>Clock Jitter Cleaner with Dual Loop PLLs.  Elsewhere referred to just as &quot;the PLL&quot;.</td></tr><tr><td>1</td><td>AD9684</td><td>Dual Analog-to-Digital Converter (ADC).</td></tr><tr><td>2</td><td>AD9122</td><td><p>Dual 16-Bit 1230 MSPS TxDAC+ Digital-to-Analog Converter (DAC).</p></td></tr></tbody></table><h3><code>tools/scan_idelay</code></h3><ac:structured-macro ac:name="code" ac:schema-version="1" ac:macro-id="42974549-d7e1-41ed-a717-60e50cf13c00"><ac:parameter ac:name="language">text</ac:parameter><ac:plain-text-body><![CDATA[usage: scan_idelay [-h] [-a ADDR] [-f F_RF] [-s IDELAY] [-n CAPTURE_COUNT]
                   [-m CLOCK_MODE]

Scan for best IDELAY setting

optional arguments:
  -h, --help        show this help message and exit
  -a ADDR           Set physical address of card. If not specified then use
                    card 0
  -f F_RF           RF frequency, used to calculate number of samples
  -s IDELAY         If set, set IDELAY to this after test
  -n CAPTURE_COUNT  Number of data points captured for each sample
  -m CLOCK_MODE     Configure clock mode before running scan
```
Scans through ADC clock to data delays and shows result from reading test pattern.  Needs to be run on initial commissioning of new hardware, and should be checked after updating firmware.

tools/find_freq
```text
$ ./find_freq 499.682
VCO0 D = 5
(R2 =  55, N2 = 1374 = 2 *  687), offset = +91.3%
(R2 =  57, N2 = 1424 = 2 *  712), offset = +65.8%
(R2 =  58, N2 = 1449 = 3 *  483), offset = +53.7%
(R2 =  59, N2 = 1474 = 2 *  737), offset = +42.0%
(R2 =  61, N2 = 1524 = 2 *  762), offset = +19.8%
(R2 =  63, N2 = 1574 = 2 *  787), offset =  -1.1%
VCO1 D = 6
(R2 =  46, N2 = 1379 = 7 *  197), offset = +88.7%
(R2 =  53, N2 = 1589 = 7 *  227), offset =  -7.1%
```
Searches through possible settings for clock PLL divisors to meet the given target frequency (in MHz).  Returns a list of possible VCOs and a list of possible divisors in descending order of offset.  The offset percentage indicates how far the target frequency is from the tunable centre frequency as a percentage of the full tunable range (±10-4).



*****

[[category.storage-team]] 
[[category.confluence]] 
