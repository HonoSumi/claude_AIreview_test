import java.io.*;
import java.util.Base64;

public class SessionManager {
    public UserSession restoreSession(String sessionData) {
        try {
            byte[] decodedBytes = Base64.getDecoder().decode(sessionData);
            ByteArrayInputStream bis = new ByteArrayInputStream(decodedBytes);
            ObjectInputStream ois = new ObjectInputStream(bis);
            UserSession session = (UserSession) ois.readObject();
            ois.close();
            return session;
        } catch (Exception e) {
            return null;
        }
    }

    public String saveSession(UserSession session) {
        try {
            ByteArrayOutputStream bos = new ByteArrayOutputStream();
            ObjectOutputStream oos = new ObjectOutputStream(bos);
            oos.writeObject(session);
            oos.close();
            return Base64.getEncoder().encodeToString(bos.toByteArray());
        } catch (Exception e) {
            return null;
        }
    }

    public static void main(String[] args) {
        SessionManager manager = new SessionManager();
        UserSession session = new UserSession("test", "test");
        String sessionData = manager.saveSession(session);
        UserSession restoredSession = manager.restoreSession(sessionData);
    }
}

class UserSession implements Serializable {
    private String username;
    private String role;

    public UserSession(String username, String role) {
        this.username = username;
        this.role = role;
    }

    public String getUsername() {
        return username;
    }

    public String getRole() {
        return role;
    }
}