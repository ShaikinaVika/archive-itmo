package attacks.physical;
import ru.ifmo.se.pokemon.*;

final public class Submission extends PhysicalMove {
    public Submission(){
        super(Type.FIGHTING,80,80);
    }
    protected void applySelfDamage(Pokemon att, double damage) {
       att.setMod(Stat.HP,(int)Math.round(damage/4));
    }
    protected String describe(){
        return "использует Submission. наносит себе четверть нанесенного урона";
    }
}
