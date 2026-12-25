#[test]
fn tails() {
    fn same(a: &[u8], b: &[u8]) -> bool {
        a.iter().eq(b.iter())
    }
    let queue = [4, 2, 4];
    let short = &queue[..2];
    assert!(queue.iter().zip(short).all(|(a, b)| a == b));
    assert!(!same(&queue, short));
    assert!(!same(short, &queue));
    assert!(!same(&queue, &[2, 4, 4]));
    assert!(same(&queue, &queue));
    assert!(same(&[], &[]));
    assert!(!same(&[], &queue));
}

#[test]
fn imports() {
    let parse = |s| parse_rate(Some(s));
    for (input, rejected) in [
        (["44100", "bad", "48000"], vec![1]),
        (["", "0", "bad"], vec![0, 1, 2]),
    ] {
        let silent = input.into_iter().flat_map(parse).count();
        let (valid, failed): (Vec<_>, Vec<_>) = input
            .into_iter()
            .enumerate()
            .map(|(index, text)| (index, parse(text)))
            .partition(|(_, result)| result.is_ok());
        assert_eq!(silent, valid.len());
        assert_eq!(valid.len() + failed.len(), input.len());
        let positions: Vec<_> = failed.into_iter().map(|(index, _)| index).collect();
        assert_eq!(positions, rejected);
    }
}

#[test]
fn sized() {
    fn label<T: AsRef<str> + ?Sized>(text: &T) -> &str {
        text.as_ref().trim()
    }
    let name = String::from("  Monitor  ");
    assert_eq!(label::<str>(&name), "Monitor");
    assert_eq!(label::<String>(&name), "Monitor");
}

#[test]
fn lookup() {
    let calls = Cell::new(0);
    let resolve = |tracks: Option<&[u8]>| {
        tracks.ok_or("crate missing").and_then(|items| {
            calls.set(calls.get() + 1);
            items.first().copied().ok_or("crate empty")
        })
    };
    assert_eq!(resolve(None), Err("crate missing"));
    assert_eq!(calls.get(), 0);
    assert_eq!(resolve(Some(&[])), Err("crate empty"));
    assert_eq!(calls.get(), 1);
    assert_eq!(resolve(Some(&[42])), Ok(42));
    assert_eq!(calls.get(), 2);
}

#[test]
fn fallback() {
    let builds = Cell::new(0);
    let summary = |cached: Option<u16>| {
        cached.unwrap_or_else(|| {
            builds.set(builds.get() + 1);
            1024
        })
    };
    assert_eq!(summary(Some(512)), 512);
    assert_eq!(builds.get(), 0);
    assert_eq!(summary(None), 1024);
    assert_eq!(builds.get(), 1);
}
