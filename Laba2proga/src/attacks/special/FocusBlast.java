package attacks.special;
import ru.ifmo.se.pokemon.*;

final public class FocusBlast extends SpecialMove {
    boolean flag = false;
    public FocusBlast(){
        super(Type.FIGHTING,120,70);
    }
    protected void applyOppEffects(Pokemon p){
        Effect e = new Effect().chance(0.1).stat(Stat.SPECIAL_DEFENSE, -1);
        flag = e.success();
        p.addEffect(e);
    }
    protected String describe(){
        if (flag) {
            return "использует Focus Blast и наносит урон. понижает специальную защиту противника на 1";
        }
        else {
            return "использует Focus Blast и наносит урон";
        }
    }
}
