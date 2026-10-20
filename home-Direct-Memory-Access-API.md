# Direct Memory Access API

For fast access to large amounts of data from the fast memory and detector memory there is a separate channel provided by a dedicated socket.  Currently only matlab support is provided for fast readout, but the socket interface is straightforward and is documented below.  See [Matlab Scripts](home-Matlab-Scripts) for documentation of the matlab scripts.

## Matlab API

See [Fast memory readout](home-Matlab-Scripts#fast-memory-readout) for documentation of readout from fast memory using Matlab.

See [Detector readout](home-Matlab-Scripts#detector-readout) for documentation of readout from detector memory using Matlab.

See below for the underlying direct socket API.

## Socket API

To make a data request over the socket interface the client should connect to `$(server):$(port)` where `$(server)` is found by reading PV `$(device):INFO:HOSTNAME` and `$(port)` by reading PV `$(device):INFO:SOCKET`.  A one line command should be sent terminated by a single `'\n'` newline character, and the response will be as documented below.

Two commands are supported, `M` for memory readout and `D` for detector readout.  Both commands can be preceded by an option `R` character which affects error handling:

- If `R` is not specified and a parsing error or locking error occurs (for example, `L` is specified and the target cannot be locked) then a newline terminated error string describing the failure is returned.  If no error occurs the first character returned will always be null `'\0'`.
- If `R` is specified then the leading null character is never sent, but if an error occurs then nothing is returned and the server will just close the connection.

All values returned (apart from the error string described above) are integers in little endian format.

### Fast memory readout

```
[R] M count [F] [O offset] [C channel] [B bunch | [D decimation] [T tune]] [L [W timeout]]
```

For example:

```text
$ echo M1 |nc ts-di-lmbf-01 8888 |hd
00000000  00 f0 ff fe ff e4 ff fd  ff d0 ff fa ff f0 ff fe  |................|
00000010  ff cc ff fa ff 00 00 00  00 e0 ff fc ff d8 ff fb  |................|
00000020  ff e8 ff fd ff e0 ff fc  ff d8 ff fb ff 04 00 01  |................|
...
00000e90  00 e4 ff fd ff e8 ff fd  ff d8 ff fb ff d8 ff fb  |................|
00000ea0  ff                                                |.|
```

Here the leading null can be suppressed by sending `RM1` instead.  Data is returned as a sequence of pairs of 16-bit integers, alternating between values from channel 0 and channel 1, and with a leading null character, unless `R` or `C` options are used to change the behaviour.

#### Data format

The format of the returned data depends on the selected options.  The following blocks of data may be sent, depending on options:

1. Unless `R` is specified, an initial null byte is sent to indicate success, or the entire returned data is a printable error message.
2. An optional eight byte header, if option `F` selected:

<table>
<tr>
<th>Offset</th>
<th>Length</th>
<th>Description</th>
</tr>
<tr>
<td>0</td>
<td>4</td>
<td>Number of samples that will be sent.</td>
</tr>
<tr>
<td>4</td>
<td>2</td>
<td>Number of channels per sample, 1 or 2.</td>
</tr>
<tr>
<td>6</td>
<td>2</td>
<td>

Specifies the memory format for each sample in the data stream, as determined by the command options.   One of the following values:

<table>
<tr>
<th>

**Format**

<figure></figure></th>
<th>

**Data Type**

<figure></figure></th>
<th>

**Bytes per Sample**

<figure></figure></th>
<th>

**Option**

<figure></figure></th>
<th>

**Description**
</th>
</tr>
<tr>
<td>0</td>
<td>int16</td>
<td>2</td>
<td>

\-
</td>
<td>

Raw samples as read from memory.  Used if neither `D` nor `T` selected.
</td>
</tr>
<tr>
<td>1</td>
<td>float32</td>
<td>4</td>
<td>

`D`
</td>
<td>

Averaged samples.  Used if `D` is selected without `T`.
</td>
</tr>
<tr>
<td>2</td>
<td>complex64</td>
<td>8</td>
<td>

`T`
</td>
<td>Averaged frequency shifted samples in IQ complex format.</td>
</tr>
</table>

</td>
</tr>
</table>

3. The data is sent as specified in the header above with each sample occupying 2, 4, or 8 bytes according to whether `D` or `T` have been selected.

#### Command Options

| Argument | Description |
|----------|-------------|
| `R` | This option suppresses the leading zero and error reporting. |
| `count` | This mandatory argument specifies how many turns of data have been requested. |
| `F` | If this option is set then the memory data will be preceded by an eight byte header describing the format of the data.  The header format is described above. |
| `O offset` | Starting offset in turns from trigger point, defaults to 0, can be signed. |
| `C channel` | If this is set then `channel` must be 0 or 1 and only the requested channel is sent. |
| `B bunch` | If specified then data for the selected bunch only will be sent.  This cannot be combined with `D` or `T`. |
| `D decimation` | If specified then turns will be averaged over the specified number of turns, bunch-by-bunch, to reduce the amount of data returned.  If `T` is not specified data will be returned as 32-bit IEEE floats. |
| `T tune` | If specified then data will be frequency shifted by multiplying by $\exp{ \left( 2 \pi i \frac{f_\mathrm{T}}{N_\text{turn}} t \right) }$, where $f_\mathrm{T}$ is the selected frequency and $N_\text{turn}$ is the number of bunches per turn, and $t$ counts bunches. |
| `L` | This requests that the channel be locked for readout. |
| `W timeout` | This specifies an optional timeout for locking.  The timeout value should be supplied as an integer number of milliseconds.  The default timeout is 0. |

### Detector readout

```
[R] D axis [F] [S [L]] [T] [L [W timeout]]
```

#### Data Format

The format of returned data depends on the selected options.  The following blocks of data may be sent, depending on options:

1. Unless `R` is specified, an initial null byte is sent to indicate success, or the entire returned data is a printable error message.
2. A optional twelve byte header, if option `F` selected:

| Offset | Length | Description |
|--------|--------|-------------|
| 0 | 1 | Number of active detectors. |
| 1 | 1 | Mask of active detectors, detector `n` is active if bit `n` is set for `n` in range 0 to 3. |
| 2 | 2 | Compensation delay in bunches. |
| 4 | 4 | Number of samples `N` captured by detector. |
| 8 | 4 | Number of bunches in a machine revolution. |

3. Detector data.  This consists of `N` rows of samples where each row consists of a pair of 32-bit samples I, Q in sequence for each active detector.  For example, if 2 detectors are active then the data sequence would be (where $I_{n,t}$ and $Q_{n,t}$ are the samples for detector $n$ at time $t$):

    $I_{0,0} ; Q_{0,0} ; I_{1,0} ; Q_{1,0} ; I_{0,1} ; Q_{0,1} ; I_{1,1} ; Q_{1,1} ; \dots ; I_{0,N-1} ; Q_{0,N-1} ; I_{1,N-1} ; Q_{1,N-1}$

    Note that the detector data is not corrected for phase, see below for the correction algorithm.

4. Frequency scale, if option `S` selected.  This is a sequence of `N` integers recording the sweep frequency of each sample.  The integer size and scaling factor depend on whether `S` or `SL` was specified, as shown in the table below:

| Arg | Integer bits | Scaling |
|-----|--------------|---------|
| `S` | 32 | $K_S = 2^{-32}$ |
| `SL` | 64 | $K_S = 2^{-48}$ |

The sweep frequency is recorded in units of $K_S$ revolutions per bunch, such that the frequency in tunes is obtained by multiplying by the number of bunches in the machine.  In other words, given a frequency reading of $s$ as an integer, the corresponding tune frequency is $K_S\ s\ N_\text{turn}$ and the frequency in Hertz is $K_S\ s\ f_{\text{rf}}$ where $N_\text{turn}$ is the number of bunches per machine revolution and $f_\text{rf}$ is the machine RF frequency in Hertz.

5. Timebase, if option `T` selected.  This is a sequence of `N` 32-bit integers recording the start time of each sample in units of machine turns.

| Argument | Description |
|----------|-------------|
| `R` | This option suppresses the leading zero and error reporting. |
| `axis` | This mandatory argument specifies for which axis data will be returned. |
| `F` | If this option is set then the detector data will be preceded by a twelve byte header describing the format of the data.  The header format is described above. |
| `S [L]` | If this option is set then the frequency scale is sent immediately after the detector readout data.  If `L` is specified as well then the frequency scale is sent as a sequence of 48 bit numbers padded to 64 bits, otherwise the scale is set as 32 bit numbers.  In the latter case the frequency resolution is reduced accordingly. |
| `T` | If this option is set then the timebase scale is sent immediately after the frequency scale if sent, otherwise immediately after the detector data.  |
| `L` | This requests that the channel be locked for readout. |
| `W timeout` | This specifies an optional timeout (in millisecond) for locking.  The timeout value should be supplied as an integer number of milliseconds.  The default timeout is 0. |

> [!caution]
> **Restriction on options.**  Note that it is impossible to specify 32-bit frequency scale with locking and no timebase: the option string for this would be `SL`, which is interpreted as a request for 48-bit frequency scale.

As noted above, the detector data is not corrected for phase advance.  To do this correction, the following conversion is recommended:

- Read compensation delay from field 2 (bytes 2-3) in header, call this $`d`$ bunches.
- Capture raw detector data as a sequence of I,Q pairs and convert to complex numbers $z_t = 2^{-31}(\text{I}_t + i\text{Q}_t)$ (here we have scaled to maximum range of ±1).
- Capture raw frequency scale $s_t$ and scale to $f_t = K_S s_t$.
- Compute corrected data as $c_t = \exp(-2 i \pi\ d\ f_t) z_t$.
