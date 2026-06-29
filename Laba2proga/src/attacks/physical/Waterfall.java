package attacks.physical;
import ru.ifmo.se.pokemon.*;

final public class Waterfall extends PhysicalMove {
    boolean flag = false;
    public Waterfall(){
        super(Type.WATER,80,100);
    }
    protected void applyOppEffects(Pokemon p){
        int chance = (int)(Math.random()*101);
        if (chance <=20) {
            flag=true;
            Effect.flinch(p);
        }
    }
    protected String describe(){
        if (flag) {
            return "использует Waterfall и наносит урон. накладывает страх на противника";
        }
        else {
            return "использует Waterfall и наносит урон";
        }
    }
}
