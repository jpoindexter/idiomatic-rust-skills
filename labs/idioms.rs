#![forbid(unsafe_code)]
// Isolated examples. No device, clock or network is needed.
use std::borrow::Cow;
use std::cell::Cell;
use std::num::NonZeroU32;
use std::rc::{Rc, Weak};

#[derive(Debug, PartialEq)]
struct Frames(usize);
#[derive(Debug, PartialEq)]
struct Bytes(usize);

fn stereo_bytes(Frames(n): Frames) -> Option<Bytes> {
    n.checked_mul(2 * size_of::<f32>()).map(Bytes)
}

#[test]
fn units() {
    assert_eq!(stereo_bytes(Frames(32)), Some(Bytes(256)));
    assert_eq!(stereo_bytes(Frames(usize::MAX)), None);
}

#[test]
fn ownership() {
    let mut cue_frames = vec![3, 5];
    let sum = cue_frames.iter().sum::<i32>();
    for frame in &mut cue_frames {
        *frame += 1;
    }
    let consumed: Vec<_> = cue_frames.into_iter().rev().collect();
    assert_eq!((sum, consumed), (8, vec![6, 4]));
}

fn cleaned(input: &str) -> Cow<'_, str> {
    if input.contains('_') {
        Cow::Owned(input.replace('_', " "))
    } else {
        Cow::Borrowed(input)
    }
}

#[test]
fn cow() {
    assert!(matches!(cleaned("Room A"), Cow::Borrowed("Room A")));
    let edited = cleaned("Room_A");
    assert!(matches!(edited, Cow::Owned(_)));
    assert_eq!(edited, "Room A");
}

#[test]
fn snapshots() {
    let old = Rc::new(vec![1_u8, 3]);
    let mut current = Rc::clone(&old);
    assert!(Rc::ptr_eq(&old, &current));
    Rc::make_mut(&mut current).push(7);
    assert_eq!(old.as_slice(), [1, 3]);
    assert_eq!(current.as_slice(), [1, 3, 7]);
}

#[derive(Debug, PartialEq)]
enum LoadError {
    Missing,
    BadRate,
}

fn parse_rate(s: Option<&str>) -> Result<NonZeroU32, LoadError> {
    s.ok_or(LoadError::Missing)?
        .parse()
        .map_err(|_| LoadError::BadRate)
}

#[test]
fn errors() {
    assert_eq!(parse_rate(None), Err(LoadError::Missing));
    assert_eq!(parse_rate(Some("0")), Err(LoadError::BadRate));
    assert_eq!(parse_rate(Some("44100")).map(NonZeroU32::get), Ok(44100));
}

struct Permit<'a>(&'a Cell<u32>);
impl Drop for Permit<'_> {
    fn drop(&mut self) {
        self.0.set(self.0.get() + 1);
    }
}

fn prepare(drops: &Cell<u32>, rate: Option<&str>) -> Result<u32, LoadError> {
    let _permit = Permit(drops);
    Ok(parse_rate(rate)?.get())
}

#[test]
fn cleanup() {
    let count = Cell::new(0);
    assert_eq!(prepare(&count, None), Err(LoadError::Missing));
    assert_eq!(count.get(), 1);
    assert_eq!(prepare(&count, Some("48000")), Ok(48000));
    assert_eq!(count.get(), 2);
}

#[test]
fn observer() {
    let view = Rc::new(Cell::new(0));
    let mut listeners = vec![Rc::downgrade(&view)];
    let mut deliver = |n| {
        listeners.retain(|listener: &Weak<Cell<i32>>| {
            let Some(target) = listener.upgrade() else {
                return false;
            };
            target.set(n);
            true
        });
        listeners.len()
    };
    assert_eq!(deliver(7), 1);
    assert_eq!(view.get(), 7);
    drop(view);
    assert_eq!(deliver(8), 0);
}

#[derive(Default)]
struct Deck {
    generation: u64,
    playing: bool,
}

enum Command {
    Replace,
    Play(u64),
    Stop,
}

impl Deck {
    fn apply(&mut self, command: Command) {
        match command {
            Command::Play(token) if token == self.generation => self.playing = true,
            Command::Play(_) => {}
            Command::Stop | Command::Replace => {
                self.generation = self.generation.checked_add(1).expect("example exhausted");
                self.playing = false;
            }
        }
    }
}

#[test]
fn commands() {
    let mut deck = Deck::default();
    let old = Command::Play(deck.generation);
    deck.apply(Command::Replace);
    deck.apply(old);
    assert!(!deck.playing);
    deck.apply(Command::Play(deck.generation));
    assert!(deck.playing);
    let queued = Command::Play(deck.generation);
    deck.apply(Command::Stop);
    deck.apply(queued);
    assert!(!deck.playing);
}

#[test]
fn ordering() {
    let original = ["A", "B", "C", "A"];
    let mut ordered = original.to_vec();
    let mut unordered = original.to_vec();
    assert_eq!(ordered.remove(1), unordered.swap_remove(1));
    assert_eq!(ordered, ["A", "C", "A"]);
    assert_eq!(unordered, ["A", "A", "C"]);
}

struct Paused(Frames);
struct Playing(Frames);

impl Paused {
    fn play(self) -> Playing {
        Playing(self.0)
    }
}

impl Playing {
    fn pause(self) -> Paused {
        Paused(self.0)
    }
}

#[test]
fn states() {
    let ready = Paused(Frames(17));
    let resumed = ready.play().pause();
    assert_eq!(resumed.0, Frames(17));
}

trait Peak {
    fn peak(&self) -> f32;
}
impl<const N: usize> Peak for [f32; N] {
    fn peak(&self) -> f32 {
        self.iter().map(|v| v.abs()).fold(0.0, f32::max)
    }
}

#[test]
fn dispatch() {
    let short = [-0.75, 0.0];
    let long = [0.25, 0.5, 0.0];
    let signals: [&dyn Peak; 2] = [&short, &long];
    assert_eq!(signals.map(Peak::peak), [0.75, 0.5]);
}

#[test]
fn iterator_errors() {
    let mut rates = [Some("48000"), None, Some("96000")].into_iter();
    let parsed: Result<Vec<_>, _> = rates.by_ref().map(parse_rate).collect();
    assert_eq!(parsed, Err(LoadError::Missing));
    assert_eq!(rates.next(), Some(Some("96000")));
}

include!("boundaries.rs");
