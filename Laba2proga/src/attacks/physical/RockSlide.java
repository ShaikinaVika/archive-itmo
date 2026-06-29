package attacks.physical;
import ru.ifmo.se.pokemon.*;

final public class RockSlide extends PhysicalMove {
    boolean flag = false;
    public RockSlide(){
        super(Type.ROCK,75,90);
    }
    protected void applyOppEffects(Pokemon p){
        int chance = (int)(Math.random()*101);
        if (chance <=30) {
            flag = true;
            Effect.flinch(p);
            }
    }
    protected String describe(){
        if (flag) {
            return "использует Rock Slide и наносит урон. накладывает страх на противника";
        }
        else {
            return "использует Rock Slide и наносит урон";
        }
    }
}
