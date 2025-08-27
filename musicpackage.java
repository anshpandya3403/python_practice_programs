

package musicpackage;

public class MusicPlayer {
    private String playlist[];
    private boolean isPlaying;
    private int n;

    public MusicPlayer() {
        playlist = new String[20];
        isPlaying = false;
        n=0;
    }

    public void play() {
        if (n>0) {
            isPlaying = true;
            System.out.println("Playing: " + playlist[n]);
        } else {
            System.out.println("Playlist is empty. Add songs to the playlist first.");
        }
    }

    public void pause() {
        if (isPlaying) {
            isPlaying = false;
            System.out.println("Paused: " + playlist[n]);
        } else {
            System.out.println("Music is not currently playing.");
        }
    }

    public void stop() {
        if (isPlaying) {
            isPlaying = false;
            System.out.println("Stopped: " + playlist[n]);
        } else {
            System.out.println("Music is not currently playing.");
        }
    }

    public void addToPlaylist(String song) {
        playlist[n]=song;
        n++
        System.out.println("Added to playlist: " + song);
    }
}
