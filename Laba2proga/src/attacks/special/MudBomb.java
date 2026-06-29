package attacks.special;
import ru.ifmo.se.pokemon.*;

final public class MudBomb extends SpecialMove {
    boolean flag = false;
    public MudBomb(){
        super(Type.GROUND,65,85);
    }
    protected void applyOppEffects(Pokemon p){
        Effect e = new Effect().chance(0.3).stat(Stat.ACCURACY, -1);
        flag = e.success();
        p.addEffect(e);
    }
    protected String describe(){
        if (flag) {
            return "использует Mud Bomb и наносит урон. понижает точность атаки противника на 1";
        }
        else {
            return "использует Mud Bomb и наносит урон";
        }
    }
}
