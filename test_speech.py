import pyttsx3

print("Testing speech engine...")

try:
    engine = pyttsx3.init()
    
    # List available voices
    voices = engine.getProperty('voices')
    print(f"\nFound {len(voices)} voice(s):")
    for i, voice in enumerate(voices):
        print(f"  {i}: {voice.name} - {voice.id}")
    
    # Set properties
    engine.setProperty('rate', 120)
    if len(voices) > 0:
        engine.setProperty('voice', voices[0].id)
        print(f"\nUsing voice: {voices[0].name}")
    
    # Test speech
    print("\nAttempting to speak: 'Hello, this is a test'")
    engine.say("Hello, this is a test")
    engine.runAndWait()
    print("Speech completed!")
    
    engine.stop()
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

print("\nTest complete!")
