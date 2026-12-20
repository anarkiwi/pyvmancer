"""Transport interfaces shared by the MIDI and serial backends."""

import abc
import time


def drain_bytes(read_once, timeout):
    """Wait for input, then drain the available burst."""
    deadline = time.monotonic() + max(0.0, timeout)
    out = bytearray()
    while True:
        chunk = read_once()
        if chunk:
            out.extend(chunk)
        elif out or time.monotonic() >= deadline:
            return bytes(out)
        else:
            time.sleep(0.001)


class MidiTransport(abc.ABC):
    """A bidirectional stream of raw MIDI bytes."""

    @abc.abstractmethod
    def send(self, data):
        """Write raw MIDI bytes to the device."""

    @abc.abstractmethod
    def receive(self, timeout=0.0):
        """Read available MIDI bytes, waiting up to ``timeout`` seconds."""

    @abc.abstractmethod
    def close(self):
        """Release the underlying resource."""

    @property
    def name(self):
        """Human-readable identifier for this transport instance."""
        return type(self).__name__

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
        return False


class ByteTransport(abc.ABC):
    """A bidirectional byte stream carrying the newline-delimited shell protocol."""

    @abc.abstractmethod
    def write(self, data):
        """Write raw bytes to the device."""

    @abc.abstractmethod
    def read(self, timeout=0.0):
        """Read available bytes, waiting up to ``timeout`` seconds."""

    def present(self):
        """True while the device behind this transport is enumerated, False once gone, None if unknowable."""
        return None

    @abc.abstractmethod
    def close(self):
        """Release the underlying resource."""

    @property
    def name(self):
        """Human-readable identifier for this transport instance."""
        return type(self).__name__

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
        return False
